import streamlit as st
import pickle
import pandas as pd
import requests
import time

poster_cache = {}

def fetch_poster(movie_id):
    if movie_id in poster_cache:
        return poster_cache[movie_id]

    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=4f1a79271aaf8467a250c547df920258&language=en-US"

    for attempt in range(3):   # try 3 times
        try:
            response = requests.get(url, timeout=6)

            if response.status_code == 200:
                data = response.json()
                poster_path = data.get("poster_path")

                if poster_path:
                    full_path = "https://image.tmdb.org/t/p/w500" + poster_path
                    poster_cache[movie_id] = full_path
                    return full_path

        except:
            pass

        time.sleep(0.4)   # wait before retrying

    # After 3 failed attempts
    poster_cache[movie_id] = "https://via.placeholder.com/300x450?text=No+Image"
    return poster_cache[movie_id]

movies_df = pickle.load(open('movies.pkl','rb'))
movies_list = movies_df['title'].values

def recommend(movie):
    movie_index = movies_df[movies_df['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_listt = sorted(list(enumerate(distances)),reverse = True,key = lambda x:x[1])[1:6]

    recommended_movies = []
    recommended_movie_posters = []
    for i in movies_listt:
      movie_id = movies_df.iloc[i[0]].movie_id
      print("movie",movie_id)
      #fetch poster from API
      recommended_movie_posters.append(fetch_poster(movie_id))
      recommended_movies.append(movies_df.iloc[i[0]].title)
    return recommended_movies,recommended_movie_posters



similarity = pickle.load(open('similarity.pkl','rb'))
st.title('Movie Recommender System')

selected_movie_name = st.selectbox(
    "How would you like to be contacted?",
    movies_list,
)

if st.button("Recommend"):
    names,poster = recommend(selected_movie_name)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(names[0])
        st.image(poster[0])
    with col2:
        st.text(names[1])
        st.image(poster[1])

    with col3:
        st.text(names[2])
        st.image(poster[2])
    with col4:
        st.text(names[3])
        st.image(poster[3])
    with col5:
        st.text(names[4])
        st.image(poster[4])
