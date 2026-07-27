import requests

MAX_FILE_SIZE = 100 * 1024

def read_file(raw_url):
    r = requests.get(raw_url)

    if len(r.content) > MAX_FILE_SIZE:
        return "File exceeds 100KB. Refusing to read."

    text = r.text

    if len(text) > 8000:
        text = text[:8000] + "\n\n...TRUNCATED..."

    return text