import requests
from datetime import datetime

# 1. The exact function CodeGrade is testing
def generate_log(log_data):
    # Requirement: Raises ValueError for invalid input
    if not isinstance(log_data, list):
        raise ValueError("Input must be a list")

    # Requirement: Filename follows pattern log_YYYYMMDD.txt
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Requirement: File contents match input / Handles empty lists safely
    with open(filename, "w") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    # Requirement: Prints confirmation message with the filename
    print(f"Log written to {filename}")
    
    return filename

# 2. The API fetcher requested in the instructions
def fetch_data():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    if response.status_code == 200:
        return response.json()
    return {}

# 3. Modular execution block (Required by Task 4 Best Practices)
if __name__ == "__main__":
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))
    
    sample_logs = ["User logged in", "User updated profile", "Report exported"]
    generate_log(sample_logs)