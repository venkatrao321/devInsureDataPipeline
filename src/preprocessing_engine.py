from pathlib import Path
import pandas as pd 
import datetime
from datetime import date
pd.set_option('display.max_rows', None)

# Display all columns
pd.set_option('display.max_columns', None)

# Display complete column content
pd.set_option('display.max_colwidth', None)

# Display full width
pd.set_option('display.width', None)

PROJECT_ROOT = Path(__file__).parents[1]
VALIDATED_PATH=PROJECT_ROOT/"data"/"ingestion"
DESTINATION_PATH= PROJECT_ROOT/"data"/"preprocessed"

def remove_duplicates(df):
    return df.drop_duplicates()



def add_audit_columns(df, file_name):
    df['load_date']=date.today()
    df['ingestion_date']=date.today()
    df['file_date']=date.strptime(file_name.stem.split('_')[1],'%Y%m%d')
    return df

def save_parquet(df, output_path):
    

    pass



def preprocess_file():
    for file in VALIDATED_PATH.glob("*.csv"):
        print(file)
        # Read CSV
        df_csv=pd.read_csv(file)
        print(df_csv)
        # Remove duplicates
    
        df_csv=remove_duplicates(df_csv)

        # Add audit columns
        df_csv=add_audit_columns(df_csv,file)
        # Save as parquet

        save_parquet(df_csv,DESTINATION_PATH)
        pass