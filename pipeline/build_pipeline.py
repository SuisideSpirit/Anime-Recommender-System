from src.dataloader import AnimeDataLoader
from src.vector_store import VectorStoreBuilder
from dotenv import load_dotenv 
from utils.logger import get_logger
from utils.custom_exception import CustomException

# to make a new vector store
load_dotenv()
logger = get_logger(__name__)

def main():
    try:
        logger.info("Starting to build pipeline") 

        loader = AnimeDataLoader(r"data\anime_with_synopsis.csv", r"data/anime_updated.csv")
        processed_csv = loader.load_and_process()

        logger.info("Data loaded and processed")

        vector_builder = VectorStoreBuilder(processed_csv)
        vector_builder.build_and_save_vector_store()

        logger.info("vector store build sucessfully...")

        logger.info("pipeline build sucessfully...")

    except Exception as e :
        logger.error(f"Failed to execute pipeline {str(e)}") 
        raise CustomException("Error during building vector store" ,e )

if __name__ == "__main__":
    main()