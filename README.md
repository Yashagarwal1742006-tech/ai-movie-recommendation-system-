# 🎬 CineMatch – AI Movie Recommendation System

**Discover your next favourite movie with intelligent content-based recommendations.**

CineMatch is a machine learning-based movie recommendation web application developed using Python and Streamlit. It recommends movies similar to a user's selected movie by analyzing movie genres, keywords, cast, director, and overview.

The application uses **TF-IDF Vectorization and Cosine Similarity** to identify movies with similar content and provides an interactive movie discovery experience.

## 🚀 Features

- **Movie Recommendations:** Get 10 similar movie recommendations based on your selected movie.
- **Content-Based Filtering:** Analyzes movie metadata to calculate similarity between movies.
- **Movie Search:** Search and select movies from a dataset of 4,800+ movies.
- **Movie Posters:** Fetches movie posters using the TMDB API.
- **Movie Information:** Displays ratings, genres, release years, and descriptions.
- **Interactive Interface:** User-friendly web application built with Streamlit.
- **Optimized Performance:** Uses caching to improve application performance and reduce repeated API requests.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing and manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and similarity calculation |
| TF-IDF | Text feature extraction |
| Cosine Similarity | Movie similarity calculation |
| Streamlit | Web application interface |
| TMDB API | Movie poster retrieval |
| python-dotenv | Secure API key management |

## 🧠 Machine Learning Approach

CineMatch uses a content-based recommendation approach.

**1. Data Collection and Preprocessing**

- Loads movie and credits datasets.
- Merges datasets using movie IDs.
- Extracts genres, keywords, cast, and director information.
- Handles missing values and prepares movie metadata.

**2. Feature Engineering**

Combines multiple movie attributes into a single text feature:

- Genres
- Keywords
- Cast
- Director
- Movie overview

**3. TF-IDF Vectorization**

Uses `TfidfVectorizer` to convert textual movie features into numerical vectors.

**4. Similarity Calculation**

Uses cosine distance through Scikit-learn's Nearest Neighbors algorithm to identify movies with similar content.

**5. Recommendation Generation**

Returns the top 10 similar movies, excluding the selected movie.

## 📁 Project Structure

```text
ai-movie-recommendation-system-/
│
├── data/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── recommender.py
│   └── poster_service.py
│
├── assets/
│
├── tests/
│
├── app.py
├── test_loader.py
├── test_recommender.py
├── test_poster.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run CineMatch locally.

**1. Clone the repository**

```bash
git clone https://github.com/Yashagarwal1742006-tech/ai-movie-recommendation-system-.git
```

**2. Navigate to the project directory**

```bash
cd ai-movie-recommendation-system-
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment**

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Configure TMDB API**

Create a `.env` file in the root directory and add your TMDB API key:

```env
TMDB_API_KEY=your_tmdb_api_key_here
```

You can obtain an API key from [The Movie Database (TMDB)](https://www.themoviedb.org/).

Never upload your actual `.env` file or API key to GitHub.

**7. Run the application**

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Dataset

CineMatch uses the TMDB 5000 Movies and Credits datasets, containing information about approximately 4,800 movies.

The datasets provide movie metadata, including genres, cast, crew, keywords, and descriptions.

## 🔮 Future Improvements

- User-based personalized recommendations.
- Advanced movie filtering by genre and rating.
- Movie watchlist functionality.
- User ratings and feedback.
- Deployment to a cloud platform.

## 👨‍💻 Author

Developed as an independent machine learning and Python development project.

**GitHub Repository:**  
https://github.com/Yashagarwal1742006-tech/ai-movie-recommendation-system-

## 📌 Disclaimer

This product uses the TMDB API but is not endorsed or certified by TMDB.

