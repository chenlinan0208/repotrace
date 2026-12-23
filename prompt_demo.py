import json
import re
from urllib.request import Request, urlopen
from retrieval import find_reference


error = input("Paste a Python error: ")

with open("issues.json", encoding="utf-8") as file:
    issues = json.load(file)

issue = find_reference(error, issues)

source = None
if isinstance(issue, dict):
    source = issue
    issue = f"[{source['id']}] {source['summary']}"
    if source["url"]:
        issue += f"\nSource: {source['url']}"

citation_instruction = (
    f"Write one step directly supported by the reference case. "
    f"Put [{source['id']}] at the end of that step only. "
    "Leave any general troubleshooting steps uncited."
    if source
    else "Say no matching reference was found. Give general advice without citations."
)

prompt = f"""Suggest up to three troubleshooting steps for this error:
{error}

Reference case:
{issue}

{citation_instruction}
If the source only proposes a fix, describe it as a proposal and say whether the source confirms that it was released.
"""

print(prompt)

payload = {
    "model": "qwen2.5:3b-instruct",
    "prompt": prompt,
    "stream": False,
}
request = Request(
    "http://localhost:11434/api/generate",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
)
with urlopen(request, timeout=120) as response:
    answer = json.load(response)["response"]

cited_ids = set(re.findall(r"\[([ID][0-9]+)\]", answer))
allowed_ids = {source["id"]} if source else set()

unexpected_ids = cited_ids - allowed_ids
missing_citation = bool(allowed_ids and not (cited_ids & allowed_ids))

if unexpected_ids or missing_citation:
    print("Citation check failed.")
    print("Unexpected citation IDs:", sorted(unexpected_ids))
    if missing_citation:
        print("Missing citation: expected one of", sorted(allowed_ids))
    if source:
        print(f"\nRetrieved reference:\n{issue}")
    raise SystemExit(1)

print("\nModel answer:")
print(answer)

if source and source["id"] in cited_ids and source["url"]:
    print(f"[{source['id']}] {source['url']}")