import os 
import pandas as pd

def validate_file():
    
    source_files_path=r'E:\venkatesh\python\devInsureDataPipeline\SourceFiles'
    control_files_path=r'E:\venkatesh\python\devInsureDataPipeline\ControlFiles'
    destinationPath=r'E:\venkatesh\python\devInsureDataPipeline\data\ingestion'
    for controlfile in os.listdir(control_files_path):
        for sourcefile in os.listdir(source_files_path):
            with open(f'{source_files_path}\{sourcefile}', "r", encoding="utf-8") as sfile:
                csv_df=pd.read_csv(sfile)                    
                print(csv_df)
            with open(f'{control_files_path}\{controlfile}','r', encoding="utf-8") as cfile:
                json_df= pd.read_json(cfile)
                print(json_df)
        # self.copyfileSourceToDestination(sourcePath,destinationPath)