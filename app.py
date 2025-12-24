import requests
import csv
import time
import urllib.parse


BASE_URL = "https://apihub.latlong.ai/v4/geocode.json"
API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJUb2tlbklEIjoiMjQ4NzQ0YzUtMGIyZC00NzM2LThlOWMtZTQ4MWI5OTAzZjZmIiwiQ2xpZW50SUQiOiJhNWZmMGQ3NC1mN2EwLTQzY2ItOTBhYS0zN2ExMmZhNTU1YWEiLCJCdW5pdElEIjoxNjI3MSwiQXBwTmFtZSI6InJpdGlneWFzQGdtYWlsLmNvbW1haWxzaWdudXAiLCJBcHBJRCI6MTk5NTQsIlRpbWVTdGFtcCI6IjIwMjUtMTItMjQgMTI6NTA6NDgiLCJleHAiOjE3NzAxODA2NDh9.V4hpagAZZi8hiSIfazW05P-Lp-CY08JMbDhAt1D6Fts"   # <-- put your real key here

HEADERS = {
    "Authorization": "X-Authorization-Token",
    "X-Authorization-Token": API_KEY
}



def get_lat_long(address):
    params = {
        "address": address,
        "accuracy_level": "true"
    }

    try:
        response = requests.get(
            BASE_URL,
            headers=HEADERS,
            params=params,
            timeout=10
        )

        if response.status_code == 200:
            data = response.json()

            

            if data.get("status") == "success" and "data" in data:
                lat = data["data"].get("latitude")
                lon = data["data"].get("longitude")

                if lat and lon:
                    return lat, lon
                else:
                    print(f"⚠️ No coordinates found for {address}")
                    return None, None
            else:
                print(f"⚠️ API returned failure for {address}")
                print(data)
                return None, None

        else:
            print(f"❌ HTTP Error {response.status_code} for {address}")
            print(response.text)
            return None, None

    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed for {address}")
        print(e)
        return None, None



def main():
    results = []

    # Read Mumbai locations
    with open("locations.txt", "r", encoding="utf-8") as file:
        locations = [line.strip() for line in file if line.strip()]

    print("\n📍 Fetching coordinates using LatLong.ai Geocoding API (v4)\n")

    for loc in locations:
        full_address = f"{loc}, Mumbai, Maharashtra, India"

        lat, lon = get_lat_long(full_address)

        print(f"{loc} → {lat}, {lon}")

        results.append({
            "location": loc,
            "latitude": lat,
            "longitude": lon
        })

        time.sleep(1)  

    # Save output
    with open("output.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["location", "latitude", "longitude"]
        )
        writer.writeheader()
        writer.writerows(results)

    print("\n✅ Data saved to output.csv")


if __name__ == "__main__":
    main()
