import requests

API_URL = "https://api.example.com/data"
API_KEY = "YOUR_API_KEY_HERE"

def main():
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/json"
    }

    try:
        response = requests.get(API_URL, headers=headers)
        response.raise_for_status()

        data = response.json()
        print("Success:", data)

    except requests.exceptions.HTTPError as http_err:
        print("HTTP error:", http_err)
    except Exception as e:
        print("General error:", e)

if __name__ == "__main__":
    main()
