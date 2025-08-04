import tkinter as tk
import requests
from tkinter import messagebox

API_KEY = "AIzaSyAYOxQg21Wa1Ny2lW6FkwkZYp0nBljieh0"

def get_geocode(address):
    url = f"https://maps.googleapis.com/maps/api/geocode/json?address={address}&key={API_KEY}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        if data["results"]:
            location = data["results"][0]["geometry"]["location"]
            return location["lat"], location["lng"]
        else:
            return None
    else:
        return None

def check_city_limits(address):
    location = get_geocode(address)
    if location:
        lat, lon = location
        url = f"https://geo.fcc.gov/api/census/block/find?latitude={lat}&longitude={lon}&format=json"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            if data["County"]["name"]:
                return f"{address}: {data['County']['name']} County, {data['State']['name']}"
            else:
                return f"{address}: County not found"
        else:
            return f"{address}: Error retrieving county information"
    else:
        return f"{address}: Could not determine location"

def process_addresses(addresses):
    results = []
    for address in addresses:
        status = check_city_limits(address)
        results.append(status)
    return results

def submit_addresses():
    addresses = text_input.get("1.0", "end-1c").splitlines()
    results = process_addresses(addresses)
    result_text.delete("1.0", "end")
    for result in results:
        result_text.insert("end", result + "\n")

root = tk.Tk()
root.title("City Limits Checker")

tk.Label(root, text="Enter addresses (one per line):").pack()

text_input = tk.Text(root, height=10, width=50)
text_input.pack()

submit_button = tk.Button(root, text="Submit", command=submit_addresses)
submit_button.pack()

tk.Label(root, text="Results:").pack()

result_text = tk.Text(root, height=10, width=50)
result_text.pack()

root.mainloop()
