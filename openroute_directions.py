import requests
import json

directions_api = "https://router.project-osrm.org/route/v1/driving/"

geocode_api = "https://nominatim.openstreetmap.org/search"

def geocode_address(address):
    params = {
        "q": address,
        "format": "json",
        "limit": 1
    }
    response = requests.get(geocode_api, params=params, headers={"User-Agent": "Mozilla/5.0"})
    if response.status_code == 200:
        json_data = response.json()
        if json_data:
            lon = float(json_data[0]["lon"])
            lat = float(json_data[0]["lat"])
            coords = [lon, lat]
            print(f"Geocoded coordinates for '{address}': {coords}")
            return coords
        else:
            print(f"Error: No results found for address '{address}'")
            return None
    else:
        print(f"Error: {response.status_code} - {response.text}")
        return None

while True:
    orig = input("Starting Location: ")
    if orig.lower() in ("quit", "q"):
        break
    dest = input("Destination: ")
    if dest.lower() in ("quit", "q"):
        break

    orig_coords = geocode_address(orig)
    dest_coords = geocode_address(dest)

    if not orig_coords or not dest_coords:
        print("Unable to geocode one or both addresses. Please try again.\n")
        continue

    url = f"{directions_api}{orig_coords[0]},{orig_coords[1]};{dest_coords[0]},{dest_coords[1]}?overview=false"

    response = requests.get(url)
    json_data = response.json()

    if response.status_code == 200:
        if "routes" in json_data and json_data["routes"]:
            route = json_data["routes"][0]
            print("\nAPI Status: Successful route call.\n")
            print("=============================================")
            print(f"Directions from {orig} to {dest}")
            duration = route.get("duration", "N/A")
            distance = route.get("distance", "N/A")
            print(f"Trip Duration: {duration} seconds")
            print(f"Distance: {distance} meters")
            print("=============================================\n")
        else:
            print("Error: No routes found in the response.")
    else:
        print(f"Error: {response.status_code} - {response.text}")
