
import streamlit as st

from src.data_loader import load_and_preprocess_data
from src.recommender import MovieRecommender
from src.poster_service import get_movie_poster

# ---------------- POSTER CACHE ----------------

@st.cache_data(ttl=86400)
def cached_movie_poster(movie_id):
    return get_movie_poster(movie_id)


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="CineMatch | Movie Recommendations",
    page_icon="🎬",
    layout="wide"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
    .stApp {
        background-color: #101018;
        color: white;
    }

    h1, h2, h3 {
        color: #ffffff;
    }

    /* Main heading */
    .main-title {
        text-align: center;
        font-size: 48px;
        font-weight: 800;
        color: #ff4b6e;
        margin-bottom: 5px;
    }

    /* Subtitle */
    .subtitle {
        text-align: center;
        color: #b8b8c7;
        font-size: 18px;
        margin-bottom: 30px;
    }

    /* Movie card */
    .movie-card {
        background: linear-gradient(145deg, #1c1c29, #252536);
        border: 1px solid #343449;
        border-radius: 14px;
        padding: 14px;
        margin-bottom: 18px;
        transition: transform 0.25s ease, border-color 0.25s ease;
    }

    .movie-card:hover {
        transform: translateY(-5px);
        border-color: #ff4b6e;
    }

    /* Movie title */
    .movie-title {
        color: #ffffff;
        font-size: 17px;
        font-weight: 700;
        margin-top: 10px;
    }

    /* Movie information */
    .movie-info {
        color: #b8b8c7;
        font-size: 13px;
    }

    /* Recommendation button */
    div.stButton > button {
        background-color: #ff4b6e;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 25px;
        font-weight: bold;
        transition: background-color 0.2s ease;
    }

    div.stButton > button:hover {
        background-color: #e63e60;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------

@st.cache_data
def load_movies():
    return load_and_preprocess_data()


@st.cache_resource
def load_model():
    movies = load_movies()

    recommender = MovieRecommender()
    recommender.fit(movies)

    return recommender


try:
    movies = load_movies()
    recommender = load_model()

except Exception as error:
    st.error(f"Unable to load the recommendation system: {error}")
    st.stop()


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">🎬 CineMatch</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Discover your next favourite movie with AI-powered recommendations.'
    '</div>',
    unsafe_allow_html=True
)


# ---------------- MOVIE SELECTION ----------------

st.subheader("Find Movies You'll Love")

movie_titles = sorted(movies["title"].dropna().unique().tolist())

selected_movie = st.selectbox(
    "Search or select a movie",
    movie_titles,
    index=None,
    placeholder="Start typing a movie name..."
)

recommend_button = st.button(
    "✨ Get Recommendations",
    width="stretch"
)


# ---------------- RECOMMENDATIONS ----------------

if recommend_button:

    if not selected_movie:
        st.warning("Please select a movie first.")

    else:
        recommendations = recommender.recommend_movies(
            selected_movie,
            n_recommendations=10
        )

        if recommendations.empty:
            st.warning("No recommendations found.")

        else:
            st.success(
                f"Movies similar to {selected_movie}"
            )

            st.markdown("---")

            # Display recommendations in five columns
            for start in range(0, len(recommendations), 5):

                cols = st.columns(5)

                for col, (_, movie) in zip(
                    cols,
                    recommendations.iloc[start:start + 5].iterrows()
                ):

                    with col:
                        st.markdown('<div class="movie-card">', unsafe_allow_html=True)

                        poster_url = cached_movie_poster(
                            int(movie["id"])
                        )

                        if poster_url:
                            st.image(poster_url, width=300)
                        else:
                            st.image(
                                "https://placehold.co/300x450?text=No+Poster",
                                width=300
                            )

                        st.markdown(f"**{movie['title']}**")
                        release_date = movie["release_date"]

                        if release_date:
                            release_year = str(release_date)[:4]
                            st.caption(f"📅 Release Year: {release_year}")

                        st.caption(
                            f"⭐ Rating: {movie['vote_average']}/10"
                        )

                        st.caption(
                            f"🎯 Match: {movie['similarity_score']:.1%}"
                        )

                        genres = movie["genres"]

                        if isinstance(genres, list) and genres:
                            genre_text = " | ".join(genres[:3])
                            st.caption(f"🎭 {genre_text}")
                        else:
                            st.caption("🎭 Genre not available")
                            overview = movie["overview"]

                        if isinstance(overview, str) and overview.strip():
                            short_overview = overview[:120] + "..."
                            st.caption(short_overview)
                        else:
                            st.caption("No description available.")
                        st.markdown('</div>', unsafe_allow_html=True)




# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#888899;">
        Built with Python, Streamlit and Machine Learning
        <br>
        CineMatch - AI Movie Recommendation System
    </div>
    """,
    unsafe_allow_html=True
)

