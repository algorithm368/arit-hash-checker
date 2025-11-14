import argparse
import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()
VT_API = os.getenv("VT_API_KEY")
BASE_URL = "https://www.virustotal.com/api/v3/files/"


def check_hash(file_hash: str):
    if not VT_API:
        print("Error: VT_API_KEY environment variable not set.")
        sys.exit(1)

    url = BASE_URL + file_hash
    headers = {"x-apikey": VT_API}

    resp = requests.get(url, headers=headers)

    if resp.status_code == 404:
        print("Hash not found in VirusTotal.")
        return

    if resp.status_code != 200:
        print(f"Request failed: {resp.status_code}")
        return

    data = resp.json()
    stats = data["data"]["attributes"]["last_analysis_stats"]

    print("=== VirusTotal Result ===")
    print(f"Hash: {file_hash}")
    print(f"Malicious: {stats['malicious']}")
    print(f"Suspicious: {stats['suspicious']}")
    print(f"Undetected: {stats['undetected']}")
    print("=========================")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--hash", required=True, help="File hash to check in VirusTotal"
    )
    args = parser.parse_args()

    check_hash(args.hash)


if __name__ == "__main__":
    main()
