# Python Automation Script

A lightweight Python automation tool that fetches data from a public API and logs events to a timestamped text file.

## Features
* **API Integration:** Uses the `requests` library to fetch JSON data.
* **Automated Logging:** Generates a timestamped file (`log_YYYYMMDD.txt`) and safely writes data to it.
* **Error Handling:** Validates inputs and raises a `ValueError` if the log data is not formatted as a list.

## Setup
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the script: `python lib/generate_log.py`