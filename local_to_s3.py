import os
import boto3
import logging
from datetime import datetime
from configurations import path,bucket,file_object_dct
try:
    timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M')
    logfile_name = f"Logs/my_script_log{timestamp}.txt"
    logging.basicConfig(
        filename = logfile_name,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s')
    print(f"Started Data Loader process at {timestamp}")
    logging.info(f"Started Data Loader process at {timestamp}")
    s3_client = boto3.client("s3")
    for file in os.listdir(path):
        print(f"started loading {file} into the s3 bucket")
        logging.info(f"started loading {file} into the s3 bucket")
        if file not in file_object_dct.keys():
            print(f"Skipping file {file} as it is not present in file object mapping")
            logging.info(f"Skipping file {file} as it is not present in file object mapping")
        else:
            try:    
                file_name = os.path.join(path,file)
                object_name = file_object_dct[file]
                s3_client.upload_file(file_name,bucket,object_name)
                print(f"{file} Loaded into the S3 bucket successfully")
                logging.info(f"{file} Loaded into the S3 bucket successfully")
            except Exception as e:
                print(f"Error Occured {e}")
                logging.info(f"Error occured {e}")
except Exception as e:
    print(f"Error Occured {e}")
    try:
        logging.info(f"Error Occured {e}")
    except:
        pass