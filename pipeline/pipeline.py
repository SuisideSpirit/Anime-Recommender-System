import sys
import os

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)
from src.vector_store import VectorStoreBuilder
from src.recommender import AnimeRecommender
from config.config import GROQ_API_KEY, MODEL_NAME
from utils.logger import get_logger
from utils.custom_exception import CustomException

logger = get_logger(__name__)

class AnimeRecommenndationPipeline:
    def __init__(self,persisit_dir:str = 'chroma_db'):
        try:
            logger.info("Initializing Anime Recommendation Pipeline")

            vector_builder = VectorStoreBuilder(csv_path="" , persist_dir=persisit_dir)

            retriever = vector_builder.load_vector_store().as_retriever()

            self.recommender = AnimeRecommender(retriever,GROQ_API_KEY,MODEL_NAME)

            logger.info("Pipeleine initialised successfully")

        except Exception as e:
            logger.error(f"Failed to initailze pipeline {str(e)}")
            raise CustomException("Error during pipeline initialization" , e) 
        
    def recommend(self,query:str) -> str:
        try:
            logger.info(f"Recieved query {query}")

            recommendation = self.recommender.get_recommendation(query)

            logger.info("Recommendation generated sucessfully")

            return recommendation
        except Exception as e :
            logger.error(f"Failed to get recommendation {str(e)}") 
            raise CustomException("Error during getting recommendation" ,e )


