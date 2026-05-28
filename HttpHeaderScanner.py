import requests
import argparse

parser = argparse.ArgumentParser(description='Touching URL')
parser.add_argument('url', nargs='?', help='Enter URL')
parser.add_argument('-o', '--output', type=str, help='Save output to file')
parser.add_argument('-v', '--verbose', action='store_true', help='Show all headers')
parser.add_argument('-t', '--timeout', type=int, default=5, help= 'how many seconds to wait for server')
parser.add_argument('-s', '--silent', action='store_true', help='Hide output')
parser.add_argument('-f', '--file', type=str, help='take the input from a file')

args = parser.parse_args()
urls = []

if args.file:
    with open(args.file, 'r', encoding="utf-8") as file:
        for line in file.readlines():
            urls.append(line.strip())

if args.url:
    urls.append(args.url.strip())

session = requests.session()

for url in urls:
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    try:
        response = session.get(url, timeout=args.timeout)
        result = [f"Status Code: {response.status_code}", f"URL: {url}"]

        if args.verbose:
            result.append("\nHEADERS:")
            for key, val in response.headers.items():
                result.append(f"{key}: {val}\n")

        else:
            result.append(f"X-Frame-Options: {response.headers.get('X-Frame-Options', 'Not set')}")

        if not args.silent:
            print("\n".join(result))

        if args.output:
            with open(args.output, "a", encoding="utf-8") as file:
                file.write("\n".join(result))
                file.write("\n" + '-' * 50 + "\n")

            print(f"\nSaved to {args.output}")

    except requests.exceptions.RequestException as e:
        print(f"Error in {url}: {e}")

    print("-" * 50)