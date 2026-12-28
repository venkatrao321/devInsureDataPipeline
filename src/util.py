import os
import shutil
import json
import datetime
def copyfileSourceToDestination(sourcePath,destinationPath):
        for file in os.listdir(sourcePath):
            source_path=os.path.join(sourcePath,file)
            name,extention=os.path.splitext(file)
            newfilename=f'{name.split('_')[0]}_{datetime.now().strftime("%Y%m%d")}{extention}'
            destination_Path=os.path.join(destinationPath,newfilename)
            if(os.path.isfile(source_path)):
                if(os.path.isfile(destination_Path)):
                    os.remove(destination_Path)
                shutil.copy(source_path,destination_Path)
                

def load_config():
    print("Loading configuration...")
    sourcePath=r'E:\venkatesh\python\devInsureDataPipeline\ControlFiles'
    destinationPath=r'E:\venkatesh\python\devInsureDataPipeline\config\control_files'
    copyfileSourceToDestination(sourcePath,destinationPath)
    for file in os.listdir(destinationPath):
        file_path = os.path.join(destinationPath, file)
        if os.path.isfile(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f) 
                    
                data['file_name'] = data['file_name'].replace('yyyymmdd',datetime.now().strftime('%Y%m%d'))
                 
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4)