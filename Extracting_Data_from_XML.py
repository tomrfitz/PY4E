import ssl
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

serviceurl = "http://py4e-data.dr-chuck.net/comments_1701713.xml"

# Ignore SSL certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = serviceurl
print("Retrieving", url)
uh = urllib.request.urlopen(url, context=ctx)

data = uh.read()
print("Retrieved", len(data), "characters")
tree = ET.fromstring(data)

counts = tree.findall(".//count")
sum = 0
for i in range(len(counts)):
    sum += int(counts[i].text)
print("Count:", len(counts))
print("Sum:", sum)
