import markdown2 as md
class Backend():
  def __init__(self, apikey, blogfile="demo.md", template="template.html"):
    with open(blogfile, 'r') as f:
      self.blog = f.read()
    
    with open(templatefile, 'r') as f:
      self.template = f.read()
  
  def md_to_html(self, md):
    '''
    converts the given .md file to html to insert into the template
    '''

    html = md.markdown(post, extras=["tables", "footnotes", "fenced-code-blocks", "latex", "smarty-pants"])
    return html
  
  def html_to_file(self, html, template):
    '''
    inserts the html file into the template
    '''

    for line in template:
      if "[!!insert!!]" in line:
        # do the thing
