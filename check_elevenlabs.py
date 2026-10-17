import requests

from config import get_elevenlabs_key

URL = "https://api.elevenlabs.io/v1/user/subscription"


def read_error_info(response):
    """Return (message, status) from a server error, with safe fallbacks."""
    try:
        data = response.json()
    except ValueError:
        return "no detail", None
    if not isinstance(data, dict):
        return "no detail", None
    detail = data.get("detail")
    if isinstance(detail, dict):
        return str(detail.get("message", "no message")), detail.get("status")
    if detail is not None:
        return str(detail), None
    return "no detail", None


def check_connection():
    try:
        api_key = get_elevenlabs_key()
    except RuntimeError as error:
        print(f"Configuration error: {error}")
        return None

    headers = {"xi-api-key": api_key}

    try:
        response = requests.get(URL, headers=headers, timeout=10)
    except requests.exceptions.Timeout:
        print("Error: the request took too long (timeout).")
        return None
    except requests.exceptions.ConnectionError:
        print("Error: could not connect. Check your internet.")
        return None
    except requests.exceptions.RequestException as error:
        print(f"Error: unexpected request problem ({type(error).__name__}).")
        return None

    print("Status code:", response.status_code)

    if response.status_code == 401:
        message, status = read_error_info(response)
        if status == "missing_permissions":
            print("The key was recognized, but it is missing a permission.")
        else:
            print("Authentication failed: the API key is invalid or missing.")
        print("Server message:", message)
        return None
    if response.status_code == 429:
        print("Too many requests. Wait a little and try again.")
        return None
    if not response.ok:
        message, _ = read_error_info(response)
        print("The server returned an error.")
        print("Server message:", message)
        return None

    try:
        data = response.json()
    except ValueError:
        print("Error: the server answer is not valid JSON.")
        return None

    if not isinstance(data, dict):
        print("Error: the answer has an unexpected shape.")
        return None
    return data


def main():
    data = check_connection()
    if data is None:
        return
    print("Connection OK.")
    print("Plan:", data.get("tier", "not available"))
    print("Characters used:", data.get("character_count", "not available"))
    print("Character limit:", data.get("character_limit", "not available"))


if __name__ == "__main__":
    main()