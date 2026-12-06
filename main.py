import markdown2 as md

with open('demo.md', 'r') as f:
  text = f.read()

html = md.markdown(text, extras=["tables", "footnotes", "fenced-code-blocks", "latex", "smarty-pants"])
print(html)
