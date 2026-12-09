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
from mdit_py_plugins.section_ref import section_ref_plugin

class Backend():
  def __init__(self, apikey):
    self.apikey = apikey
    self.md = markdown_it.MarkdownIt("commonmark")
    self.md.enable(["replacements", "smartquotes", "linkify", "table"])

    plugins = [
      footnote_plugin,
      gfm_plugin,
      gfm_autolink_plugin,
      deflist_plugin,
      tasklists_plugin,
      anchors_plugin,
      container_plugin,
      texmath_plugin,
      sub_plugin,
      superscript_plugin,
      section_ref_plugin
    ]

    for plugin in plugins:
      self.md.use(plugin)
    
  
  def md_to_html(self, blog):
    '''
    converts the given .md file to html to insert into the template
    '''

    html = md.render(blog, extras=["tables", "footnotes", "fenced-code-blocks", "latex", "smarty-pants"])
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
        indent = start
    
    new_html = ""
    new_html += template.split("\n")[insert_line - 1] + "\n"
    
    for line in html.split("\n"):
      new_html += (" " * indent) + line + "\n"
    
    new_html += template.split("\n")[insert_line + 1]

    return new_html
  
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
