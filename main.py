import requests

def fetch_api_data():
    url = "https://api.github.com/users/octocat"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        return data
    else:
        return None

def save_to_file(data):
    with open("output.txt", "w") as f:
        f.write(str(data))

if __name__ == "__main__":
    result = fetch_api_data()
    if result:
        save_to_file(result)
        print("Data saved successfully")
    else:
        print("API call failed")