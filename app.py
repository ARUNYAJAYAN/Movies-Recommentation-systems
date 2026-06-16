import streamlit as st
import pickle
import joblib

st.title("Movie Recommendation System")

with open("movie_model.pkl", "rb") as m:
    model = pickle.load(m)

similarity = joblib.load("similarity.joblib")

movies = model['title']


def recommend(movie):
    movie_index = movies[movies == movie].index[0]  # get the index of the selected movie
    recommendation = similarity[movie_index]  # similarity scores for that movie
    movie_list = sorted(enumerate(recommendation), reverse=True, key=lambda x: x[1])[1:6]  # top 5 similar movies
    recommended_movies = []
    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]])
    return recommended_movies

movie = st.selectbox("Select a movie:", movies)

if st.button("Recommend"):
    st.write("Recommendations will be displayed here.")
    r = recommend(movie)
    for i in r:
        st.write(i)