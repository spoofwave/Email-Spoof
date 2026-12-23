"""Send one authorized test email. Legacy filename retained for compatibility."""
import argparse
import os
import sys
import requests


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sender-name", required=True)
    parser.add_argument("--sender-email", required=True)
    parser.add_argument("--recipient-email", required=True)
    parser.add_argument("--subject", required=True)
    parser.add_argument("--message", required=True, help="Message text or HTML")
    parser.add_argument("--server", required=True, type=int, choices=(1, 2))
    args = parser.parse_args()
    license_key = os.environ.get("SPOOFWAVE_LICENSE_KEY")
    if not license_key:
        parser.error("Set SPOOFWAVE_LICENSE_KEY. Do not put credentials in the script.")
    if input("This sends a real email. Only use with permission. Type SEND to continue: ") != "SEND":
        print("Cancelled.")
        return 0
    payload = vars(args)
    payload["license_key"] = license_key
    try:
        response = requests.post("https://spoofwave.com/api/email", data=payload, timeout=30)
        data = response.json()
        if not response.ok or not data.get("success"):
            print(f"Request rejected (HTTP {response.status_code}). Check the license and inputs.", file=sys.stderr)
            return 1
        print("Email accepted by the API; this does not confirm delivery.")
        return 0
    except (requests.RequestException, ValueError):
        print("Outcome unknown: request failed or returned invalid JSON. Check before resending.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
