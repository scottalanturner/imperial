"""Build the class web pages (GitHub Pages) from the Markdown files.

Run from the repo root:  python3 tools/build-pages.py
Every .md file gets an .html twin next to it (README.md becomes index.html).
Every gray box gets a big Copy button, and every picture gets a Copy picture button,
so the activities work on an iPad with nothing to download.
"""
import html, pathlib, re
import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {"tools", ".git", ".github"}

CSS = """
:root{--black:#1A1A1A;--white:#fff;--orange:#E87722;--rule:#D6D6D6;--box:#F4F4F4}
*{box-sizing:border-box}
body{margin:0;background:var(--white);color:var(--black);font-family:"Segoe UI",-apple-system,BlinkMacSystemFont,Arial,sans-serif;font-size:19px;line-height:1.5;-webkit-text-size-adjust:100%}
main{max-width:900px;margin:0 auto;padding:28px 20px 80px}
.top{font-size:15px;margin:0 0 18px}.top a{font-weight:700}
h1{font-size:36px;line-height:1.15;margin:0 0 14px}
h2{font-size:26px;margin:40px 0 12px;padding-top:16px;border-top:3px solid var(--rule)}
h3{font-size:21px;margin:28px 0 10px}
a{color:var(--black)}
hr{border:0;margin:0}
blockquote{margin:16px 0;padding:6px 0 6px 18px;border-left:6px solid var(--orange)}
table{border-collapse:collapse;width:100%;margin:12px 0;font-size:17px;display:block;overflow-x:auto}
th,td{border-bottom:2px solid var(--rule);padding:8px 10px 8px 0;text-align:left;vertical-align:top}
code{background:var(--box);padding:1px 5px;border-radius:4px;font-size:.92em}
.copywrap{margin:14px 0 22px;border:2px solid var(--black);border-radius:8px;background:var(--box)}
.copybtn{display:block;width:100%;padding:14px 16px;font-size:20px;font-weight:800;background:var(--orange);color:var(--black);border:0;border-bottom:2px solid var(--black);border-radius:6px 6px 0 0;cursor:pointer;-webkit-appearance:none;text-align:center}
.copybtn.done{background:var(--black);color:var(--white)}
pre{margin:0;padding:14px 16px;white-space:pre-wrap;word-wrap:break-word;font-size:15px;line-height:1.45;max-height:360px;overflow:auto}
pre code{background:none;padding:0;font-size:inherit}
.copywrap.short pre{max-height:none}
img{max-width:100%;height:auto;border:2px solid var(--rule);border-radius:8px}
.imgbtn{display:inline-block;margin:8px 0 18px;padding:12px 18px;font-size:18px;font-weight:800;background:var(--orange);border:2px solid var(--black);border-radius:6px;cursor:pointer;-webkit-appearance:none;color:var(--black)}
details{margin:14px 0;padding:10px 14px;border:2px solid var(--rule);border-radius:8px}
summary{font-weight:700;cursor:pointer}
.imgwrap img{max-width:360px;width:100%}
"""

JS = r"""
function copyText(t){
  if(navigator.clipboard&&window.isSecureContext){return navigator.clipboard.writeText(t)}
  return new Promise(function(ok,bad){var a=document.createElement('textarea');a.value=t;a.setAttribute('readonly','');a.style.position='fixed';a.style.top='0';a.style.opacity='0';document.body.appendChild(a);a.focus();a.select();a.setSelectionRange(0,t.length);try{document.execCommand('copy')?ok():bad()}catch(e){bad(e)}document.body.removeChild(a)})
}
function flash(b,msg,orig){b.textContent=msg;b.classList.add('done');setTimeout(function(){b.textContent=orig;b.classList.remove('done')},2500)}
document.querySelectorAll('pre').forEach(function(pre){
  var w=document.createElement('div');w.className='copywrap';
  var t=pre.innerText;if(t.split('\n').length<12)w.classList.add('short');
  var b=document.createElement('button');b.type='button';b.className='copybtn';b.textContent='Copy';
  pre.parentNode.insertBefore(w,pre);w.appendChild(b);w.appendChild(pre);
  b.addEventListener('click',function(){copyText(pre.innerText).then(function(){flash(b,'Copied. Now paste it into your AI chat.','Copy')},function(){flash(b,'Press and hold the text, Select All, then Copy','Copy')})});
});
document.querySelectorAll('main img').forEach(function(img){
  var p=img.parentNode;p.classList.add('imgwrap');
  var b=document.createElement('button');b.type='button';b.className='imgbtn';b.textContent='Copy picture';
  p.parentNode.insertBefore(b,p.nextSibling);
  b.addEventListener('click',function(){
    try{
      var blob=fetch(img.src).then(function(r){return r.blob()}).then(function(x){return x.type==='image/png'?x:new Blob([x],{type:'image/png'})});
      navigator.clipboard.write([new ClipboardItem({'image/png':blob})]).then(function(){flash(b,'Copied. Now paste it into your AI chat.','Copy picture')},function(){flash(b,'Press and hold the picture, then tap Copy','Copy picture')});
    }catch(e){flash(b,'Press and hold the picture, then tap Copy','Copy picture')}
  });
});
"""

def out_name(md):
    return md.with_name("index.html") if md.name.lower() == "readme.md" else md.with_suffix(".html")

def fix_links(body):
    def repl(m):
        href = html.unescape(m.group(2))
        if href.startswith(("http:", "https:", "mailto:", "#")):
            return m.group(0)
        path, _, frag = href.partition("#")
        path = path.replace("?raw=true", "")
        if path.endswith("/") or path in ("..", "."):
            path = path.rstrip("/") + "/index.html"
        elif path.lower().endswith("readme.md"):
            path = path[: -len("README.md")] + "index.html"
        elif path.endswith(".md"):
            path = path[:-3] + ".html"
        path = path.replace(" ", "%20")
        return f'{m.group(1)}"{html.escape(path + ("#" + frag if frag else ""))}"'
    return re.sub(r'(href=|src=)"([^"]*)"', repl, body)

def build(md):
    text = md.read_text()
    text = text.replace("<details>", '<details markdown="1">')
    # angle-bracket link targets with spaces: <path with spaces> -> path%20with%20spaces
    text = re.sub(r"\]\(<([^>]+)>\)", lambda m: "](" + m.group(1).replace(" ", "%20") + ")", text)
    body = markdown.markdown(text, extensions=["fenced_code", "tables", "md_in_html", "toc", "sane_lists"])
    body = fix_links(body)
    title = re.search(r"^# (.+)$", text, re.M)
    title = html.escape(title.group(1)) if title else "Intro to AI"
    depth = len(md.relative_to(ROOT).parts) - 1
    home = "../" * depth + "index.html"
    top = "" if depth == 0 and md.name.lower() == "readme.md" else f'<p class="top"><a href="{home}">← Class home</a></p>'
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><style>{CSS}</style></head>
<body><main>{top}
{body}
</main><script>{JS}</script></body></html>
"""
    out_name(md).write_text(page)
    return out_name(md)

if __name__ == "__main__":
    for md in sorted(ROOT.rglob("*.md")):
        if SKIP & set(md.relative_to(ROOT).parts):
            continue
        print("built", build(md).relative_to(ROOT))
