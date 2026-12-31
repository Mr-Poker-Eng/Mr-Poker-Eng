import json, math
from xml.sax.saxutils import escape as e
p=json.load(open("profile.json",encoding="utf-8"))
def cut(s,n): return s if len(s)<=n else s[:n-1]+"…"

def portrait():
    rows=[]
    for y in range(26):
        r=""
        for x in range(34):
            nx=(x-16.5)*0.58; ny=y
            head=math.hypot(nx/5.2,(ny-9)/7)
            body=math.hypot(nx/10,(ny-27)/9)
            v=head if head<=1 else body if body<=1 else None
            if v is None: r+=" "
            else:
                light=max(0,min(1,.55-nx/18-(ny-9 if head<=1 else ny-22)/30+(v**3)*.35))
                r+=".:-=+*#%@"[int(light*8)]
        rows.append(r)
    return rows

THEMES={
 "dark":dict(bg="#0B1020",glass="#141B33",line="#2C3763",text="#EAF0FF",mute="#94A0C6",a="#6EE7F9",b="#B69CFF"),
 "light":dict(bg="#EEF1FA",glass="#FFFFFF",line="#CBD3EA",text="#151B30",mute="#525C7E",a="#08718A",b="#6B46C9")}

for mode,c in THEMES.items():
    o=[f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 500" width="960" height="500" role="img" aria-labelledby="t d">
<title id="t">{e(p["name"])}, {e(p["role"])}</title>
<desc id="d">{e(p["tagline"])}. Stack: {e(", ".join(p["stack"]))}.</desc>
<style>
text{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;fill:{c["text"]};font-size:15px}}
.m{{fill:{c["mute"]}}}.a{{fill:{c["a"]}}}.b{{fill:{c["b"]}}}
.art{{fill:{c["a"]};font-size:11px;white-space:pre}}
.h{{font-family:-apple-system,Segoe UI,Helvetica,Arial,sans-serif;font-size:40px;font-weight:700}}
.cur{{animation:k 1.1s steps(1) infinite}}@keyframes k{{50%{{opacity:0}}}}
.scan{{animation:s 6s linear infinite}}@keyframes s{{from{{transform:translateY(0)}}to{{transform:translateY(340px)}}}}
@media (prefers-reduced-motion:reduce){{.cur,.scan{{animation:none}}.scan{{display:none}}}}
</style>
<rect width="960" height="500" rx="18" fill="{c["bg"]}"/>
<rect x="16" y="16" width="928" height="468" rx="14" fill="{c["glass"]}" fill-opacity=".85" stroke="{c["line"]}"/>
<path d="M16 58H944M360 58V484" stroke="{c["line"]}"/>
<circle cx="40" cy="37" r="6" fill="#FF6B6B"/><circle cx="60" cy="37" r="6" fill="#F7C948"/><circle cx="80" cy="37" r="6" fill="#3FCF8E"/>
<text x="480" y="42" text-anchor="middle" class="m">{e(cut(p["handle"],30))}/README.md</text>''']
    for i,r in enumerate(portrait()):
        o.append(f'<text class="art" x="76" y="{110+i*13}" textLength="224" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{r}</text>')
    o.append(f'<rect class="scan" x="40" y="98" width="296" height="2" fill="{c["b"]}" opacity=".5"/>')
    o.append(f'''<text x="392" y="102" class="m">$ whoami</text>
<text x="392" y="154" class="h">{e(cut(p["name"],24))}</text>
<text x="392" y="186" class="a">{e(cut(p["role"],56))}</text>
<text x="392" y="214" class="m">{e(cut(p["tagline"],58))}</text>
<text x="392" y="262" class="b">location</text><text x="500" y="262">{e(cut(p["location"],45))}</text>
<text x="392" y="290" class="b">focus</text><text x="500" y="290">{e(cut(p["focus"],45))}</text>
<text x="392" y="338" class="m">$ ls stack/</text>''')
    x,y=392,354
    for s in p["stack"][:8]:
        s=cut(s,18); w=len(s)*9+24
        if x+w>920: x,y=392,y+40
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="8" fill="{c["bg"]}" stroke="{c["line"]}"/><text x="{x+w/2}" y="{y+20}" text-anchor="middle">{e(s)}</text>')
        x+=w+10
    o.append(f'<text x="392" y="458" class="a">$</text><rect class="cur" x="408" y="444" width="9" height="17" fill="{c["a"]}"/></svg>')
    open(f"{mode}.svg","w",encoding="utf-8").write("\n".join(o))

md=[f'''<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./dark.svg">
  <img src="./light.svg" width="100%" alt="{e(p["name"])}, {e(p["role"])}. {e(p["tagline"])}">
</picture>

## About

{p["tagline"]}. Based in {p["location"]}, currently focused on: {p["focus"]}.

## Stack

{", ".join(p["stack"])}

## Projects
''']
md+=[f"- **{n}**: {d}" for n,d in p["projects"]]
md+=["\n## Contact\n"]+[f"- [{k}]({v})" for k,v in p["links"].items()]
open("README.md","w",encoding="utf-8").write("\n".join(md)+"\n")
