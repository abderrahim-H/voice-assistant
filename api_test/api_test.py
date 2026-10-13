import requests
def main():
    # 1. send a GET request to the todos/1 address
    response = requests.get("https://jsonplaceholder.typicode.com/todos/1")

    # 2. print the status code
    print("status code:", response.status_code)

    # 3. convert the answer into a Python dictionary
    data = response.json()

    # 4. print the type of data
    print("type of data:", type(data))

    # 5. print only the title
    print("title:", data["title"])
if __name__ == "__main__": 
    main()