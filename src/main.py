import shutil
import os
from datetime import datetime
import json
import ingestion_manager
import preprocessing_engine
import util

class Application:

    def __init__(self):
        print("Application initialized")

    def run_pipeline(self):
        print("Application started")
        # util.load_config()
        # ingestion_manager.validate_file()
        preprocessing_engine.preprocess_file()
        
       
    
if __name__ == "__main__":
    app = Application()
    app.run_pipeline()