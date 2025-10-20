import json
import urllib.error
import urllib.parse
import urllib.request

data = urllib.request.urlopen(
    "http://py4e-data.dr-chuck.net/comments_1701714.json"
).read()

info = json.loads(data)

sum = 0

for item in info["comments"]:
    sum += int(item["count"])

print("sum:", sum)
