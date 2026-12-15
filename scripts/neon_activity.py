"""Generate a data-grounded contribution calendar, language mix and milestones.
Uses the same GitHub API as the existing 3D city. No invented data or badges.
"""
import datetime as dt
import html
import math
import pathlib
import sys
import os
from city import fetch, level

def esc(s):
    return html.escape(str(s), quote=True)

def text(x,y,s,size=16,color="#e8eaf7",extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" {extra}>{esc(s)}</text>'

def panel(w,h,title,body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(title)}" font-family="Segoe UI,Arial,sans-serif"><defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#151941"/><stop offset=".55" stop-color="#090f25"/><stop offset="1" stop-color="#071b25"/></linearGradient><linearGradient id="edge"><stop stop-color="#8b6cff"/><stop offset=".6" stop-color="#3de0ff"/><stop offset="1" stop-color="#d7ff3c"/></linearGradient></defs><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#bg)" stroke="url(#edge)" stroke-opacity=".65"/>{text(28,39,title,17,"#d7ff3c",'font-family="monospace" font-weight="600"')}{body}</svg>'''

def render(d):
    W,H=1200,390
    out=[]
    colors=["#1a2740","#284b42","#327c55","#65bd62","#d7ff3c"]
    weeks=d["weeks"]
    pitch=min(13,700/max(1,len(weeks)))
    last=None
    for c,w in enumerate(weeks):
        for day in w["contributionDays"]:
            date=dt.date.fromisoformat(day["date"])
            x=64+c*pitch
            if date.month!=last and (c==0 or date.day<=7):
                if c>0 or date.day<24:
                    out.append(text(round(x,1),70,date.strftime("%b"),10,"#a9b5d2"))
                last=date.month
            y=83+day["weekday"]*15
            count=day["contributionCount"]
            out.append(f'<rect x="{x:.1f}" y="{y}" width="{pitch-2:.1f}" height="12" rx="2" fill="{colors[level(count)]}"><title>{date}: {count} contributions</title></rect>')
    for row, label in ((1,"Mon"),(3,"Wed"),(5,"Fri")):
        out.append(text(28,93+15*row,label,10,"#a9b5d2"))
    out.append(text(28,212,f'{d["total"]:,} contributions  •  {d["active"]} active days  •  Last 12 months',16,"#d7ff3c"))
    out.append('<path d="M780 63V220" stroke="#64748b" stroke-opacity=".4"/>')
    out.append(text(808,70,"Language mix · code size",17,"#ffffff",'font-weight="700"'))
    langs=d["langs"][:4]
    total=sum(v[0] for _,v in d["langs"]) or 1
    for i,(name,(size,color)) in enumerate(langs):
        y=101+i*31
        color=color or "#3de0ff"
        pct=100*size/total
        out.append(text(808,y,name[:20],14))
        out.append(text(1160,y,f"{pct:.1f}%",13,"#a9b5d2",'text-anchor="end"'))
        width=max(1,345*pct/100)
        out.append(f'<rect x="808" y="{y+7}" width="352" height="5" rx="2.5" fill="#26334e"/><rect x="808" y="{y+7}" width="{width:.1f}" height="5" rx="2.5" fill="{esc(color)}"><animate attributeName="opacity" values=".65;1;.65" dur="3.6s" begin="{i*.25}s" repeatCount="indefinite"/></rect>')
    if not langs:
        out.append(text(808,110,"No public language data",14,"#a9b5d2"))
    out.append(text(28,252,"~/verified-milestones",17,"#d7ff3c",'font-family="monospace"'))
    metrics=[("Best streak",str(d["streak"])+" days","#3de0ff"),("Public repos",str(d["repos"]),"#a78bfa"),("Stars earned",str(d["stars"]),"#ffbe59"),("Peak day",str(d["peak"]["contributionCount"])+" contributions","#d7ff3c")]
    for i,(label,value,color) in enumerate(metrics):
        x=28+i*288
        out.append(f'<rect x="{x}" y="267" width="278" height="75" rx="13" fill="#0a1227" stroke="{color}" stroke-opacity=".45"/><circle cx="{x+20}" cy="286" r="5" fill="{color}"><animate attributeName="opacity" values=".5;1;.5" dur="3s" begin="{i*.4}s" repeatCount="indefinite"/></circle>')
        out.append(text(x+34,292,label,14,"#a9b5d2"))
        out.append(text(x+15,325,value,23,"#ffffff",'font-weight="700"'))
    out.append(text(28,369,"Real GitHub data · milestones are not official achievement badges · updated daily",13,"#8ea1c3"))
    out.append(f'<path d="M28 375H1160" stroke="#3de0ff" stroke-opacity=".13"/><rect x="28" y="374" width="85" height="2" fill="#3de0ff" opacity=".7"><animate attributeName="x" values="28;1075;28" dur="12s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines=".42 0 .58 1;.42 0 .58 1"/></rect>')
    return panel(W,H,"~/contribution-calendar + coding-language-mix","".join(out))

if __name__ == "__main__":
    login, target = sys.argv[1:3]
    d=fetch(login, os.environ["GITHUB_TOKEN"])
    p=pathlib.Path(target)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(render(d),encoding="utf-8")
