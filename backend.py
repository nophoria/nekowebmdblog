import markdown_it
import requests
from mdit_py_plugins.footnote import footnote_plugin
from mdit_py_plugins.gfm import gfm_plugin
from mdit_py_plugins.gfm_autolink import gfm_autolink_plugin
from mdit_py_plugins.deflist import deflist_plugin
from mdit_py_plugins.tasklists import tasklists_plugin
from mdit_py_plugins.anchors import anchors_plugin
from mdit_py_plugins.container import container_plugin
from mdit_py_plugins.texmath import texmath_plugin
from mdit_py_plugins.subscript import sub_plugin
from mdit_py_plugins.superscript import superscript_plugin

class Backend():
  def __init__(self, apikey):
    self.apikey = apikey

    self.md = (
      markdown_it.MarkdownIt("commonmark")
      .use(footnote_plugin)
      .use(gfm_plugin)
      .use(gfm_autolink_plugin)
      .use(deflist_plugin)
      .use(tasklists_plugin)
      .use(anchors_plugin)
      .use(container_plugin, name="warning")
      .use(container_plugin, name="error")
      .use(texmath_plugin)
      .use(sub_plugin)
      .use(superscript_plugin)
    )

    self.md.enable(["replacements", "smartquotes", "linkify", "table"])

    
  
  def md_to_html(self, blog):
    '''
    converts the given .md file to html to insert into the template
    '''

    html = self.md.render(blog)
    return html
  
  def html_to_file(self, html, template):
    '''
    inserts the html file into the template
    '''

    substitute_line = "[!!insert!!]"
    template_lines = template.split("\n")
    for line in template_lines:
      if substitute_line in line:
        insert_line = template_lines.index(line) + 1
        print(f"insert line num: {insert_line}")
        start = line.index("[")
        indent = start
    
    new_html = []
    new_html += template_lines[:insert_line - 1]
    
    for line in html.split("\n"):
      new_html += [(" " * indent) + line]
    
    new_html += template_lines[insert_line:]

    return "\n".join(new_html)
  
  def full_convert(self, md, template):
    '''
    converts the given md file into html with the given template
    '''
    with open(md, 'r') as f:
      html = self.md_to_html(f.read())
    
    with open(template, 'r') as f:
        new_html = self.html_to_file(html, f.read())
    
    return new_html
  
  def upload_to_nekoweb(self, file, filename, path, apikey):
    '''
    uploads blog post to nekoweb
    '''

    url = "https://nekoweb.org/api/files/upload"

    files = {"files": [filename, open(file), "application/octet-stream"]}
    data = {"pathname": path}
    headers = {
        "Authorization": apikey
    }

    response = requests.request("POST", url, data=data, headers=headers, files=files)

    return response.text
