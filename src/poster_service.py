
import os
import requests

from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

TMDB_API_KEY = os.getenv("TMDB_API_KEY")

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"


def get_movie_poster(movie_id):
    """
    Fetch a movie poster using its TMDB movie ID.
    """

    if not TMDB_API_KEY:
        print("TMDB API key not found.")
        return None

    url = f"{BASE_URL}/movie/{movie_id}"

    params = {
        "api_key": TMDB_API_KEY
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        movie_data = response.json()

        poster_path = movie_data.get("poster_path")

        if poster_path:
            return f"{IMAGE_BASE_URL}{poster_path}"

        return None

    except requests.exceptions.RequestException as error:
        print(f"Error fetching movie poster: {error}")
        return None
