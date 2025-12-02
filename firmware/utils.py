import requests
import sys

from potbot_requests import make_api_request

# declaring all pin out constants here
# imu
SOIL_PIN = 21
# motor output
MOTOR_PIN = 16

#temperature/pressure/humidity (BCM MODE)
TPH_SCK = 23
TPH_SDO = 19
TPH_SDI = 21
TPH_CS  = 24
#BME280 temp and humidity using I2C 

TEMP_ADDR = 0x77
IMU_ADDR = 0x68

# Global holder for loaded environment variables (dict) or None
ENV_VARS = None


def check_internet_connection():
    """
    Makes a request to example.com to check internet connection.
    Returns True if successful, False otherwise.
    """
    try:
        response = requests.get('http://example.com', timeout=5)
        return response.status_code == 200
    
    except requests.ConnectionError:
        print("Error: Unable to connect to example.com")
        return False
    except requests.Timeout:
        print("Error: Request timed out.")
        return False
    except requests.RequestException as e:
        print(f"Error: An unexpected error occurred: {e}")
        return False

def check_api_connection():
    try:
        response = make_api_request("/ping", timeout=5)
        return response.status_code == 200
    
    except requests.ConnectionError:
        print("Error: Unable to connect to API.")
        return False
    except requests.Timeout:
        print("Error: API Request timed out.")
        return False
    except requests.RequestException as e:
        print(f"Error: An unexpected error occurred: {e}")
        return False

def check_api_auth():
    try:
        response = make_api_request("/verify_plant_creds", timeout=5)
        return response.status_code == 200
    
    except requests.ConnectionError:
        print("Error: Unable to connect to API.")
        return False
    except requests.Timeout:
        print("Error: API Request timed out.")
        return False
    except requests.RequestException as e:
        print(f"Error: An unexpected error occurred: {e}")
        return False


def load_environment_variables():
    """
    Loads environment variables from .env file.
    Returns a dictionary with the variables or None if loading fails.
    """
    global ENV_VARS

    env_vars = {}
    
    try:
        # Open and read the .env file
        with open('.env', 'r') as f:
            for line in f:
                # Skip empty lines and comments
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                
                # Split on the first '=' sign
                if '=' in line:
                    key, value = line.split('=', 1)
                    env_vars[key.strip()] = value.strip()
    
    except FileNotFoundError:
        print("Error: .env file not found")
        ENV_VARS = None
        return None
    except Exception as e:
        print(f"Error reading .env file: {e}")
        ENV_VARS = None
        return None
    
    # Check if all required variables are present
    required_vars = ['MY_PLANT_ID', 'MY_PLANT_SECRET', 'API_BASE']
    missing_vars = [var for var in required_vars if var not in env_vars]
    
    if missing_vars:
        print(f"Error: Missing required environment variables: {', '.join(missing_vars)}")
        ENV_VARS = None
        return None
    
    result = {
        'plant_id': env_vars['MY_PLANT_ID'],
        'plant_secret': env_vars['MY_PLANT_SECRET'],
        'api_base': env_vars['API_BASE']
    }

    # Store in module-level global before returning
    ENV_VARS = result
    return result
