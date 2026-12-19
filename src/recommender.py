
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors


class MovieRecommender:

    def __init__(self):
        self.movies = None
        self.vectorizer = None
        self.model = None
        self.feature_matrix = None
        self.movie_indices = None

    def prepare_features(self, movies):
        """Combine movie metadata into one text feature."""

        df = movies.copy()

        for column in ["genres", "keywords", "cast"]:
            df[column] = df[column].apply(
                lambda values: " ".join(values)
                if isinstance(values, list) else ""
            )

        df["director"] = df["director"].fillna("")
        df["overview"] = df["overview"].fillna("")

        # Give more importance to genres, cast and director
        df["combined_features"] = (
            (df["genres"] + " ") * 3
            + (df["keywords"] + " ") * 2
            + (df["cast"] + " ") * 2
            + (df["director"] + " ") * 3
            + df["overview"]
        )

        return df

    def fit(self, movies):
        """Train the content-based recommendation model."""

        self.movies = self.prepare_features(movies)

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            max_features=50000,
            ngram_range=(1, 2)
        )

        self.feature_matrix = self.vectorizer.fit_transform(
            self.movies["combined_features"]
        )

        # Find nearest movies without creating a full similarity matrix
        self.model = NearestNeighbors(
            metric="cosine",
            algorithm="brute"
        )

        self.model.fit(self.feature_matrix)

        self.movie_indices = pd.Series(
            self.movies.index,
            index=self.movies["title"].str.lower()
        )

        return self

    def recommend_movies(self, movie_title, n_recommendations=10):
        """Recommend movies similar to the selected movie."""

        if self.movies is None:
            raise RuntimeError("Train the recommendation model first.")

        if not isinstance(movie_title, str) or not movie_title.strip():
            raise ValueError("Please enter a valid movie title.")

        title = movie_title.strip().lower()

        matches = self.movies[
            self.movies["title"].str.lower() == title
        ]

        if matches.empty:
            return pd.DataFrame()

        movie_index = matches.index[0]

        distances, indices = self.model.kneighbors(
            self.feature_matrix[movie_index],
            n_neighbors=min(
                n_recommendations + 1,
                len(self.movies)
            )
        )

        recommendations = self.movies.iloc[indices[0]].copy()

        recommendations["similarity_score"] = (
            1 - distances[0]
        )

        # Remove the selected movie itself
        recommendations = recommendations[
            recommendations.index != movie_index
        ]

        # Sort by similarity, then popularity as a tie-breaker
        recommendations = recommendations.sort_values(
            by=["similarity_score", "popularity"],
            ascending=[False, False]
        )

        return recommendations.head(n_recommendations)[
            [
                "id",
                "title",
                "genres",
                "overview",
                "vote_average",
                "popularity",
                "release_date",
                "similarity_score"
            ]
        ].reset_index(drop=True)

    def search_movies(self, query, limit=10):
        """Search movies by title."""

        if self.movies is None:
            raise RuntimeError("Train the recommendation model first.")

        if not isinstance(query, str) or not query.strip():
            return pd.DataFrame()

        results = self.movies[
            self.movies["title"].str.contains(
                query.strip(),
                case=False,
                na=False
            )
        ]

        return results.head(limit)[
            ["id", "title", "genres", "vote_average"]
        ].reset_index(drop=True)
