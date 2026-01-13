Link:- https://manishmvr.streamlit.app/

🎬 Movie Recommendation System (MVR)

An intelligent Movie Recommendation System built using Machine Learning and NLP that suggests personalized movies based on user preferences and movie content similarity.

This project demonstrates real-world use of data preprocessing, NLP, vectorization, cosine similarity, and model deployment.

📌 Project Objective

To help users discover movies they will love by analyzing:

Movie genres

Overview (storyline)

Cast

Crew (director)

Keywords

and recommending similar movies using Machine Learning.

🧠 How It Works

The recommendation engine uses a Content-Based Filtering approach.

Movie data is cleaned and merged

Important features (genres, cast, keywords, overview, director) are combined

Text is converted into vectors using CountVectorizer

Cosine Similarity is applied to find similar movies

Top similar movies are recommended

🏗️ Tech Stack
Category	Tools
Language	Python
Data Processing	Pandas, NumPy
NLP	NLTK
ML	Scikit-Learn
Vectorization	CountVectorizer
Similarity	Cosine Similarity
Model Storage	Pickle
Web App	Streamlit
Dataset	TMDB 5000 Movies
📂 Dataset

We used the TMDB 5000 Movies Dataset which contains:

Movie title

Overview

Genres

Cast

Crew

Keywords

This dataset is widely used in recommender systems.

⚙️ Features

✔ Movie similarity based on storyline and genre
✔ NLP based movie understanding
✔ Fast recommendation using pre-computed similarity
✔ Interactive Web Interface
✔ Real-time movie search
