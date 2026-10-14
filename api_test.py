import requests


def get_todo(todo_id):
    url = f"https://jsonplaceholder.typicode.com/todos/{todo_id}"
    try:
        # 1. send the GET request with timeout=10
        response = requests.get(url, timeout=10)

        # 2. make Python raise an error if the status code is bad
        response.raise_for_status()

        # 3. return the dictionary
        return response.json()
    except requests.exceptions.Timeout as error:
            print(f"Error: The request timed out.")
            return None
    except requests.exceptions.ConnectionError as error:
            print(f"Error: Could not connect to the server. Check your internet connection.")
            return None
    except requests.exceptions.HTTPError as error:
            print(f"Error: the server answered with a bad status code: {error}")
            return None
    except requests.exceptions.RequestException as error:
        print(f"Error: An unexpected request problem occurred: {error}")
        return None
    
    
    


def main():
    data = get_todo(1)
    print(data)


if __name__ == "__main__":
    main()