import ssl
from urllib.request import urlopen

from bs4 import BeautifulSoup

# Ignore SSL certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = "http://py4e-data.dr-chuck.net/known_by_Malikye.html"
html = urlopen(url, context=ctx).read()
soup = BeautifulSoup(html, "html.parser")

names = []
# Retrieve all of the anchor tags
tags = soup.find_all("a", href=True)
names.append([tag.contents[0] for tag in tags][17])
idx = 0
while idx < 6:

    url = str([tag["href"] for tag in tags][17])
    html = urlopen(url, context=ctx).read()
    soup = BeautifulSoup(html, "html.parser")
    tags = soup.find_all("a", href=True)
    names.append([tag.contents[0] for tag in tags][17])
    idx += 1

print(names)
