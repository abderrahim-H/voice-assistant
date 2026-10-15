import requests

URL = "https://jsonplaceholder.typicode.com/posts"


def create_post(title, body, user_id):
    new_post = {"title": title, "body": body, "userId": user_id}
    try:
        response = requests.post(URL, json=new_post, timeout=10)
        print("Status code:", response.status_code)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print("Error: the request took too long (timeout).")
        return None
    except requests.exceptions.RequestException as error:
        print(f"Error: the request failed: {error}")
        return None


def main():
    result = create_post("test", "hello", 1)
    print("Response:", result)


if __name__ == "__main__":
    main()