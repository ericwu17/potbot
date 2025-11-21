import requests
from urllib.parse import urljoin
import utils

def make_api_request(endpoint, method='GET', **kwargs):
    """
    Make an HTTP request relative to the base API URL.

    This simple wrapper exists to allow python scripts to make requests from a relative path.
    This wrapper also handles putting the plant_id and plant_secret into the request cookies (from the utils.ENV_VARS global variable)
    
    Args:
        endpoint (str): The API endpoint path (e.g., '/ping', 'api/plant_log')
        method (str): HTTP method ('GET', 'POST', 'PUT', 'DELETE', etc.)
        **kwargs: Additional arguments to pass to requests (params, json, headers, etc.)
    
    Returns:
        requests.Response: The response object from the request
    
    Example:
        response = make_api_request('/ping', method='GET')
        response = make_api_request('/api/plant_log', method='POST', json={'logType': 'light', 'logValue', 67})
    """

    base_url = utils.ENV_VARS["api_base"]

    credentials = {
        'plant_id': utils.ENV_VARS['plant_id'],
        'plant_secret': utils.ENV_VARS['plant_secret'],
    }
    
    # Ensure base_url has a scheme
    if not base_url.startswith(('http://', 'https://')):
        base_url = 'https://' + base_url

    # Ensure base_url ends with / for proper joining
    if not base_url.endswith('/'):
        base_url += '/'

    # Remove leading slash from endpoint if present
    if endpoint.startswith('/'):
        endpoint = endpoint[1:]

    # Construct full URL
    url = urljoin(base_url, endpoint)

    # Make the request
    return requests.request(method, url, cookies=credentials, **kwargs)
