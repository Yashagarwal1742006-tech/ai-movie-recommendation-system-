
import pandas as pd
import ast


def convert_json(text):
    """Convert JSON-like string into a Python list."""
    try:
        return ast.literal_eval(text)
    except (ValueError, SyntaxError, TypeError):
        return []


def extract_names(text):
    """Extract names from genre, keyword or cast columns."""
    return [
        item["name"]
        for item in convert_json(text)
        if isinstance(item, dict) and "name" in item
    ]


def extract_cast(text, limit=5):
    """Extract top cast members."""
    cast = convert_json(text)

    return [
        member["name"]
        for member in cast[:limit]
        if isinstance(member, dict) and "name" in member
    ]


def extract_director(text):
    """Extract the movie director from crew data."""
    crew = convert_json(text)

    for member in crew:
        if (
            isinstance(member, dict)
            and member.get("job") == "Director"
        ):
            return member.get("name", "")

    return ""


def load_and_preprocess_data(
    movies_path="data/tmdb_5000_movies.csv",
    credits_path="data/tmdb_5000_credits.csv"
):
    """Load, merge and preprocess movie datasets."""

    movies = pd.read_csv(movies_path)
    credits = pd.read_csv(credits_path)

    # Merge movies and credits using movie ID
    df = movies.merge(
        credits,
        left_on="id",
        right_on="movie_id"
    )

    # Extract genres and keywords
    df["genres"] = df["genres"].apply(extract_names)
    df["keywords"] = df["keywords"].apply(extract_names)

    # Extract cast and director
    df["cast"] = df["cast"].apply(
        lambda x: extract_cast(x, limit=5)
    )

    df["director"] = df["crew"].apply(extract_director)

    # Clean movie overview
    df["overview"] = df["overview"].fillna("")

    # Keep useful columns
    df = df[
        [
            "id",
            "title_x",
            "genres",
            "keywords",
            "cast",
            "director",
            "overview",
            "vote_average",
            "vote_count",
            "popularity",
            "release_date"
        ]
    ].copy()

    # Rename title column
    df.rename(
        columns={"title_x": "title"},
        inplace=True
    )

    # Remove duplicate titles and missing values
    df.dropna(subset=["title"], inplace=True)
    df.drop_duplicates(subset=["id"], inplace=True)

    df.reset_index(drop=True, inplace=True)

    return df
