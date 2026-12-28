import os 
import pandas as pd
from pathlib import Path
import json
from datetime import date
import shutil

from audit_logger import get_logger, log_ingestion
logger = get_logger("IngestionManager")
PROJECT_ROOT = Path(__file__).parents[1]
SOURCE_PATH = PROJECT_ROOT / "SourceFiles"
CONTROL_PATH = PROJECT_ROOT / "config" / "control_files"
DESTINATION_PATH = PROJECT_ROOT / "data" / "ingestion"
def validate_file():
    results = []
    for source_file in SOURCE_PATH.glob("*.csv"):
        print(source_file.name)
        status = "INVALID"
        error_message = ""
        rows = 0
        destination_file = ""
        try:
            #find the mathcing Json file 
            control_file = CONTROL_PATH / f"{source_file.stem}.json"
            if not control_file.exists():
                raise FileNotFoundError(f"{control_file} Control file not Found")
            with open(control_file,'r',encoding='utf-8') as file:
                control_data=json.load(file)

            csv_df=pd.read_csv(source_file)
            rows= len(csv_df)

            # Validate filename
            if control_data['file_name']!=source_file.name: 
                raise ValueError('FILENAME MISMATCH')
            
            # Validate extension
            if(control_data['expected_extension']!=source_file.suffix):
                raise ValueError('EXTIONTION MISMATCH')
            
            # Validate columns 
            actual_coloum= sorted(list(csv_df.columns))
            if(sorted(control_data['expected_columns'])!= actual_coloum):
                raise ValueError('Columns MISMATCH')

            
            # Validate row count
            if (control_data["expected_rows"]!= rows):
                raise ValueError('Rows MISMATCH')


            #  Copy valid file

            parts = source_file.stem.split('_')
            parts[1] = date.today().strftime("%Y%m%d")

            source_file_withDate = '_'.join(parts)
            print(source_file_withDate)
            final_source_file=f"{source_file_withDate}{source_file.suffix}"
            
            output_file=DESTINATION_PATH/final_source_file
            if output_file.exists():

                status = "SKIPPED"
                error_message = "File already exists in destination"

                print("File already exists. Skipping copy.")

            else:

                shutil.copy2(source_file, output_file)

                destination_file = str(output_file)

                status = "VALID"

                print("File copied successfully")

        except Exception as error:
            error_message = str(error)

            print("File validation failed:", error_message)

            logger.error(
                "%s validation failed: %s",
                source_file.name,
                error_message
            )

        # Create audit log
        log_ingestion(
            file_name=source_file.name,
            status=status,
            total_rows=rows,
            source_path=str(source_file),
            destination_path=destination_file,
            error_message=error_message
        )

        #  Store result
        results.append({
            "file_name": source_file.name,
            "status": status,
            "rows": rows,
            "error": error_message
        })

   