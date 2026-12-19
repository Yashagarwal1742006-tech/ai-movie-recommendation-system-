
from src.data_loader import load_and_preprocess_data
from src.recommender import MovieRecommender

print("Loading movie dataset...")

movies = load_and_preprocess_data()

print("Training recommendation engine...")

recommender = MovieRecommender()
recommender.fit(movies)

print("\nModel trained successfully!")

print("\nRecommendations for Avatar:")

results = recommender.recommend_movies(
    "Avatar",
    n_recommendations=10
)

print(
    results[
        ["title", "genres", "similarity_score"]
    ].to_string(index=False)
)

print("\nTesting movie search:")

search_results = recommender.search_movies("Batman")

print(search_results.to_string(index=False))
