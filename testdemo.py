from backend import *

be = Backend(None, "demo.md", "template.html")
with open("demo.md", 'r') as f:
    html = be.md_to_html(f.read())
with open("template.html", 'r') as f:
    new_html = be.html_to_file(html, f.read())
print(new_html)