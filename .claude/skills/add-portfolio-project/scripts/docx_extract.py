"""Print the text of a .docx (one paragraph per line), then its hyperlinks.

Usage: python -I -X utf8 docx_extract.py "<path to .docx>"
Needs only the standard library. Hyperlinks print as: link text => URL
"""
import html, re, sys, zipfile

z = zipfile.ZipFile(sys.argv[1])
doc = z.read("word/document.xml").decode("utf8")
try:
    rels_xml = z.read("word/_rels/document.xml.rels").decode("utf8")
except KeyError:
    rels_xml = ""
rels = dict(re.findall(r'Id="(rId\d+)"[^>]*Target="([^"]+)"', rels_xml))

def text(xml):
    return html.unescape("".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", xml, re.S)))

print("=== TEXT ===")
for p in re.findall(r"<w:p[ >].*?</w:p>", doc, re.S):
    print(text(p))

print("\n=== LINKS ===")
for rid, body in re.findall(r'<w:hyperlink[^>]*r:id="(rId\d+)"[^>]*>(.*?)</w:hyperlink>', doc, re.S):
    print(text(body), "=>", html.unescape(rels.get(rid, "?")))

media = [n for n in z.namelist() if n.startswith("word/media/")]
if media:
    print("\n=== EMBEDDED IMAGES ===")
    print("\n".join(media))
