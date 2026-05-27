import requests
import argparse

parser = argparse.ArgumentParser(description='Touching URL')
parser.add_argument('url', help='Enter URL')
parser.add_argument('-o', '--output', type=str, help='Save output to file')
parser.add_argument('-v', '--verbose', action='store_true', help='Show all headers')
parser.add_argument('-t', '--timeout', type=int, default=5)

args = parser.parse_args()

url = args.url.strip()

if not url.startswith(("http://", "https://")):
    url = "https://" + url

try:
    response = requests.get(url, timeout=args.timeout)

    result = []

    if args.verbose:
        print("\nHEADERS:")
        result.append("\nHEADERS:")
        for key, val in response.headers.items():
            print(f"{key}: {val}")
            result.append(f"{key}: {val}")
    else:
        result.append(f"Status Code: {response.status_code}")
        result.append(f"URL: {url}")
        result.append(f"X-Frame-Options: {response.headers.get('X-Frame-Options', 'Not set')}")
        print("\n".join(result))

    if args.output:
        with open(args.output, "w", encoding="utf-8") as file:
            file.write("\n".join(result))

        print(f"\nSaved to {args.output}")

except requests.exceptions.RequestException as e:
    print(f"Error: {e}")
