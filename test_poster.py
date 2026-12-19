
from src.poster_service import get_movie_poster

# Test with Avatar's TMDB movie ID
movie_id = 19995

print("Testing TMDB API connection...")

poster_url = get_movie_poster(movie_id)

if poster_url:
    print("\nTMDB API connected successfully!")
    print("Avatar poster URL:")
    print(poster_url)
else:
    print("\nUnable to retrieve the poster.")
    print("Check your API key and internet connection.")
