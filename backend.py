import markdown2 as md
class Backend():
  def __init__(self, apikey, blogfile="demo.md", templatefile="template.html"):
    with open(blogfile, 'r') as f:
      self.blog = f.read()
    
    with open(templatefile, 'r') as f:
      self.template = f.read()
  
  def md_to_html(self, blog):
    '''
    converts the given .md file to html to insert into the template
    '''

    html = md.markdown(blog, extras=["tables", "footnotes", "fenced-code-blocks", "latex", "smarty-pants"])
    return html
  
  def html_to_file(self, html, template):
    '''
    inserts the html file into the template
    '''

    substitute_line = "[!!insert!!]"
    for line in template.split("\n"):
      if substitute_line in line:
        insert_line = template.split("\n").index(line)
        start = line.index("[")
        indent = start - 1
    
    new_html = ""
    new_html += template.split("\n")[insert_line - 1]
    
    for line in html:
      new_html += (" " * indent) + line
    
    new_html += template.split("\n")[insert_line + 1]

    return new_html