#!/usr/bin/env python3
"""
assemble_kit.py — assemble per-role Markdown fragments into one self-contained,
mobile-first HTML kit (one link, everything inside).

Inputs (in the working dir):
  roles.json                      list of {slug, company, title, url}
  pkg-<slug>.md                   application package (CV + cover letter)
  research-<slug>.md              company dossier (with a "verified" block on top)
  readiness-<slug>.md  (optional) interview readiness (mock Q&A, logistics, ...)

Output:
  kit.html                        one page: intro + per-role collapsible sections

Design notes:
  - Non-ASCII is entity-encoded so the page renders under any served charset.
  - IMPORTANT: CSS `content:` values must use CSS escapes (\\hex), never HTML
    entities — CSS does not parse HTML entities (would show literal &#8211;).
"""
import json, subprocess, re, sys, os

def md2html(path):
    try:
        return subprocess.run(["pandoc", "-f", "markdown", "-t", "html", path],
                              capture_output=True, text=True, check=True).stdout
    except Exception:
        return f"<p>(render error: {path})</p>"

def mark_placeholders(frag):
    # highlight [TO COMPLETE ...] / [À COMPLÉTER ...] as an editable blank
    return re.sub(r'\[(?:TO COMPLETE|À COMPLÉTER)[^\]]*\]',
                  lambda m: '<span class="ph">'+m.group(0)+'</span>', frag)

CSS = """
:root{--paper:#f4f3ef;--card:#fbfaf7;--ink:#1a1d1b;--soft:#4a504c;--line:#e2e0d8;
--accent:#1c6b50;--accent-ink:#124a37;--wash:#e6efe9;--warn:#a9502f;
--serif:"Iowan Old Style",Palatino,Georgia,serif;
--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
--mono:ui-monospace,Menlo,Consolas,monospace;}
@media(prefers-color-scheme:dark){:root{--paper:#14171a;--card:#1c2024;--ink:#e9eae5;--soft:#a7ada7;
--line:#2c3238;--accent:#5cc39c;--accent-ink:#9fe0c6;--wash:#18302a;--warn:#e08a63;}}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:16px;line-height:1.6;}
.wrap{max-width:720px;margin:0 auto;padding:0 20px 80px;}
.cover{padding:26px 0 22px;border-bottom:1px solid var(--line);}
h1{font-family:var(--serif);font-weight:600;font-size:32px;margin:8px 0;letter-spacing:-.01em;}
.lede{font-size:17px;color:var(--soft);margin:0;}
.toc{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:22px 0;}
.toc a{display:flex;justify-content:space-between;gap:12px;text-decoration:none;color:var(--ink);padding:8px 0;border-top:1px solid var(--line);font-size:15px;}
.toc a:first-of-type{border-top:none;}.toc a .ro{font-family:var(--mono);font-size:12px;color:var(--accent-ink);}
.ph{color:var(--warn);font-style:italic;}
section.role{padding-top:34px;border-top:2px solid var(--line);margin-top:30px;}
.head{display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap;}
.head h2{font-family:var(--serif);font-size:26px;font-weight:600;margin:0;}
.ann{font-family:var(--mono);font-size:12.5px;color:#fff;background:var(--accent);border-radius:999px;padding:6px 14px;text-decoration:none;white-space:nowrap;}
details{background:var(--card);border:1px solid var(--line);border-radius:12px;margin:14px 0;padding:0 16px;}
details[open]{padding-bottom:8px;}
summary{cursor:pointer;padding:14px 0;font-weight:700;font-size:15.5px;list-style:none;display:flex;justify-content:space-between;align-items:center;}
summary::-webkit-details-marker{display:none;}
summary::after{content:"+";font-family:var(--mono);color:var(--accent);font-size:20px;}
details[open] summary::after{content:"\\2013";}   /* CSS escape, NOT &#8211; */
.frag h2{font-family:var(--serif);font-size:19px;font-weight:600;margin:22px 0 7px;padding-bottom:5px;border-bottom:1px solid var(--line);}
.frag h3{font-size:15px;margin:16px 0 5px;}.frag p{margin:0 0 11px;font-size:15px;}
.frag ul,.frag ol{margin:0 0 12px 20px;padding:0;}.frag li{margin-bottom:6px;font-size:14.5px;}
.frag a{color:var(--accent-ink);word-break:break-word;}
footer{margin-top:44px;padding-top:18px;border-top:1px solid var(--line);font-family:var(--mono);font-size:11.5px;color:var(--soft);}
"""

def main():
    roles = json.load(open("roles.json", encoding="utf-8"))
    toc = ['<div class="toc">']
    for r in roles:
        toc.append(f'<a href="#{r["slug"]}"><span>{r["company"]}</span><span class="ro">{r["title"]}</span></a>')
    toc.append('</div>')

    secs = []
    for r in roles:
        pkg = mark_placeholders(md2html(f'pkg-{r["slug"]}.md'))
        res = mark_placeholders(md2html(f'research-{r["slug"]}.md'))
        rf = f'readiness-{r["slug"]}.md'
        rdy = mark_placeholders(md2html(rf)) if os.path.exists(rf) else ''
        rdy_block = (f'<details><summary>Interview readiness</summary>'
                     f'<div class="frag">{rdy}</div></details>') if rdy else ''
        secs.append(f'''<section class="role" id="{r['slug']}">
  <div class="head"><h2>{r['company']}</h2><a class="ann" href="{r['url']}">Open posting &#8594;</a></div>
  <p class="lede" style="font-size:15px;margin:6px 0 0;">{r['title']}</p>
  <details open><summary>Application package (CV + cover letter)</summary><div class="frag">{pkg}</div></details>
  <details><summary>Company dossier (who they are, who interviews you)</summary><div class="frag">{res}</div></details>
  {rdy_block}
</section>''')

    html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Application kit</title><style>{CSS}</style></head><body><div class="wrap">
<header class="cover"><h1>Your applications, already prepared</h1>
<p class="lede">{len(roles)} roles matched to your profile. For each: CV, cover letter, company dossier and interview prep.</p></header>
{''.join(toc)}
{''.join(secs)}
<footer>Drafts from a public profile. Placeholders in red = your real figures to fill. Nothing is sent without you.</footer>
</div></body></html>'''

    html = "".join(c if ord(c) < 128 else "&#%d;" % ord(c) for c in html)
    open("kit.html", "w", encoding="utf-8").write(html)
    print("kit.html:", len(html), "chars")

if __name__ == "__main__":
    main()
