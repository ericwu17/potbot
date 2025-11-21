import requests
import sys
import os

from utils import check_internet_connection, check_api_connection, check_api_auth, load_environment_variables
import utils


def main():

    env_vars = load_environment_variables()
    if env_vars is None:
        print("Exiting due to error loading environment variables.")
        sys.exit(1)

    plant_id = utils.ENV_VARS["plant_id"]


    print(f"Starting potbot firmware as plant_id `{plant_id}`")
    
    print("Checking internet connection...")
    if check_internet_connection():
        print("Internet connection OK.")
    else:
        print("Error with check_internet_connection.")
        sys.exit(1)
    
    print("Checking API connection...")
    if check_api_connection():
        print("API connection OK.")
    else:
        print("Error with check_api_connection")
        sys.exit(1)
    
    print("Checking API authentication...")
    if check_api_auth():
        print("API authentication OK.")
    else:
        print("Error with check_api_auth")
        sys.exit(1)


if __name__ == "__main__":
    main()
