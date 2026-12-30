import requests

headers = {
    "Accept": "Application/json",
}

def fetch_post():
    url = "https://jsonplaceholder.typicode.com/posts/" # stores the API endpoint we want to contact.
    params = {
        "userId" : 1
        }
    
    try:
        response = requests.get(url, headers = headers, params = params, timeout = 15) # send an HTTP GET request and the response is saved in 'response' variable.
        # It is a Response object, not a dictionary or a JSON object.
        response.raise_for_status()
        return response

    except requests.exceptions.HTTPError as error:
        print("HTTP Error: ", error)

    except requests.exceptions.ConnectionError as error:
        print("Connection Error: ", error)

    except requests.exceptions.Timeout as error:
        print("Timeout: ", error)

    except requests.exceptions.RequestException as error:
        print("Response Exception error: ", error)

    return None


    

    
    