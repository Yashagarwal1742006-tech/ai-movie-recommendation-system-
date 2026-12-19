from src.data_loader import load_and_preprocess_data

movies = load_and_preprocess_data()

print("Dataset loaded successfully!")
print("Total movies:", len(movies))

print("\nFirst five movies:")
print(movies[["title", "genres", "director"]].head())

print("\nAvailable columns:")
print(movies.columns.tolist())