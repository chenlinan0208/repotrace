import json
from urllib.request import urlopen

url = "https://api.github.com/repos/psf/requests/issues?state=closed&per_page=10"

with urlopen(url, timeout=15) as response:
    records = json.load(response)

for record in records:
    if "pull_request" in record:
        continue
    print(f"#{record['number']} {record['title']}")