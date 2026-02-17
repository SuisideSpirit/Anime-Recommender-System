import streamlit as st
from pipeline.pipeline import AnimeRecommenndationPipeline
from dotenv import load_dotenv

st.set_page_config(page_title="Anime Recommender",layout="wide")

load_dotenv()

@st.cache_resource
def init_pipeline():
    return AnimeRecommenndationPipeline()

pipeline = init_pipeline()

st.title("Anime Recommender System")
query = st.text_input("Enter your anime preferences eg : a light hearted anime with school setting")
if query:
    with st.spinner("fetching recommendation for you..."):
        response = pipeline.recommend(query) 
        st.markdown("### Recommendations")
        st.write(response)