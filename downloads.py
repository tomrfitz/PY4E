import os
import re

import requests

URLs = [
    "https://www.py4e.com/code3/mbox-short.txt",
    "http://py4e-data.dr-chuck.net/regex_sum_42.txt",
    "http://py4e-data.dr-chuck.net/regex_sum_1701709.txt",
    "http://py4e-data.dr-chuck.net/comments_42.html",
    "http://py4e-data.dr-chuck.net/comments_1701711.html",
    "https://www.py4e.com/code3/urllinks.py",
    "http://py4e-data.dr-chuck.net/known_by_Fikret.html",
    "http://py4e-data.dr-chuck.net/known_by_Malikye.html",
    "https://www.py4e.com/code3/geoxml.py",
    "http://py4e-data.dr-chuck.net/comments_42.xml",
    "http://py4e-data.dr-chuck.net/comments_1701713.xml",
    "https://www.py4e.com/code3/json2.py",
    "http://py4e-data.dr-chuck.net/comments_1701714.json",
    "http://www.py4e.com/code3/geojson.py",
    "http://www.py4e.com/code3/emaildb.py",
    "http://www.py4e.com/code3/mbox.txt",
    "http://www.py4e.com/code3/roster/roster.py",
]
for url in URLs:
    response = requests.get(url)
    match = re.search(r"[/\\][^/\\]+\.(txt|json|html|py|xml)$", url)
    if match:
        filename = match.group()
        filename = filename[1:]
        if not os.path.exists(filename):  # check if file does not exist
            open(filename, "wb").write(response.content)
        else:
            print(f"{filename} already exists, skipping download.")
    else:
        filename = None
        print("Not an accepted filetype.")
