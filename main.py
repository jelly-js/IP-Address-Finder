import requests

def fetch_address(ip=""):
    url = f"https://ipapi.co/{ip}/json/"
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        data = response.json()
        
        if "error" in data:
            print(f"Error: {data['reason']}")
            print("Invalid IP address")
            return
        
        print("\n--- IP Address Details ---")
        print(f"IP Address: {data.get('ip')}")
        print(f"City: {data.get('city')}")
        print(f"Region: {data.get('region')}")
        print(f"Country: {data.get('country_name')}")
        print(f"Postal Code: {data.get('postal')}")
        print(f"Latitude: {data.get('latitude')}")
        print(f"Longitude: {data.get('longitude')}")
        print(f"Timezone: {data.get('timezone')}")
        print(f"ISP: {data.get('org')}")
        print(f"ASN: {data.get('asn')}")
    
    except requests.RequestException as e:
        print(f"Unable to connect to the API: {e}")

ip = input("Enter an IP address (Leave blank for your own IP): ")
fetch_address(ip)