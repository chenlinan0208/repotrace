import json
from pathlib import Path
import argparse
from urllib.request import urlopen

parser = argparse.ArgumentParser(description="Fetch a Requests GitHub issue.")
parser.add_argument("issue_number", type=int)
args = parser.parse_args()

url = f"https://api.github.com/repos/psf/requests/issues/{args.issue_number}"

with urlopen(url, timeout=15) as response:
    issue = json.load(response)

record = {
    "number": issue["number"],
    "title": issue["title"],
    "body": issue["body"],
    "url": issue["html_url"],
}

with urlopen(issue["comments_url"], timeout=15) as response:
    comments = json.load(response)

record["comments"] = [
    {"body": comment["body"], "url": comment["html_url"]}
    for comment in comments
]

output_path = Path(f"fetched_issue_{args.issue_number}.json")
output_path.write_text(
    json.dumps(record, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8",
)
print(f"Saved {output_path}")