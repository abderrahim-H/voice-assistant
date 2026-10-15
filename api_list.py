import requests

URL = "https://jsonplaceholder.typicode.com/todos"


def get_todos():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print("Error: the request took too long (timeout).")
        return None
    except requests.exceptions.RequestException as error:
        print(f"Error: the request failed: {error}")
        return None


def main():
    todos = get_todos()
    if not isinstance(todos, list):
        print("Error: expected a list from the server.")
        return
    print("Number of todos:", len(todos))
    for todo in todos[:3]:
        print("-", todo["title"])


if __name__ == "__main__":
    main()