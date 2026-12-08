from backend import *
SITE = "yoursitehere"
BLOGFILE = "demo.md"

be = Backend(None)
with open("html.temp", 'w') as f:
    html = be.full_convert(BLOGFILE, "template.html")
    f.write(html)

apikey = None
print(be.upload_to_nekoweb(file="html.temp", filename=f"{BLOGFILE.strip(".md").replace(" ", "-")}.html", path=f"/{SITE}/blog/html/", apikey=apikey))