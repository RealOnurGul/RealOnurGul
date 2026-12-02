#!/usr/bin/env python3
"""Render self-contained profile art from data/profile.json (GitHub GraphQL shape).
Only name/bio, public repo metadata and aggregate calendar counts are stored.
Run: python3 scripts/render_profile.py. No dependencies or network required.
"""
from pathlib import Path
import datetime, html, json, math
ROOT=Path(__file__).resolve().parents[1]
DATA=json.loads((ROOT/'data/profile.json').read_text())
U=DATA['data']['user']; CAL=U['contributionsCollection']['contributionCalendar']
DAYS=[d for w in CAL['weeks'] for d in w['contributionDays']]
REPOS={r['name']:r for r in U['repositories']['nodes']}
def t(x,y,s,size=14,fill='var(--muted)',extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{html.escape(str(s))}</text>'
def svg(body,h,theme,title):
    colors=('#0b0e11','#f0ede6','#9ca4aa','#ff743d','#273039') if theme=='dark' else ('#edf3f8','#102e48','#47627a','#bd450f','#b7cbdc')
    bg,fg,muted,accent,line=colors
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {h}" role="img" aria-labelledby="title desc"><title id="title">{html.escape(title)}</title><desc id="desc">Custom mission control artwork for Onur Gul. Motion is decorative. Text and data remain visible without animation.</desc><defs><pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{line}" stroke-width=".5"/></pattern><radialGradient id="halo"><stop stop-color="{accent}" stop-opacity=".18"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient></defs><style>:root{{--bg:{bg};--fg:{fg};--muted:{muted};--accent:{accent};--line:{line}}}text{{font-family:Arial,Helvetica,sans-serif}}.mono{{font-family:monospace;letter-spacing:2px}}.spin{{transform-box:fill-box;transform-origin:center;animation:orbit 65s linear infinite}}.pulse{{animation:pulse 5s ease-in-out infinite}}@keyframes orbit{{to{{transform:rotate(360deg)}}}}@keyframes pulse{{50%{{opacity:.45}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><rect width="1200" height="{h}" rx="4" fill="{bg}"/><rect width="1200" height="{h}" fill="url(#grid)" opacity=".45"/>{body}</svg>'''
def orbit(cx,cy,r,seed=0):
    s=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="var(--line)"/><circle cx="{cx}" cy="{cy}" r="{r-12}" fill="none" stroke="var(--line)" stroke-dasharray="2 8"/>'
    for i in range(72):
        a=i*math.pi/36;x=cx+math.cos(a)*r;y=cy+math.sin(a)*r
        z=10 if i%6==0 else 4
        s+=f'<path d="M{x:.2f} {y:.2f}l{math.cos(a)*z:.2f} {math.sin(a)*z:.2f}" stroke="var(--muted)" opacity=".4"/>'
    return s

def hero(theme):
    s='<defs><clipPath id="field"><rect x="640" y="76" width="510" height="352"/></clipPath><linearGradient id="shine"><stop stop-color="var(--fg)"/><stop offset=".45" stop-color="var(--fg)"/><stop offset=".5" stop-color="var(--accent)"/><stop offset=".55" stop-color="var(--fg)"/><stop offset="1" stop-color="var(--fg)"/></linearGradient></defs>'
    s+="""<style>
    .tunnel{transform-origin:900px 250px;animation:warp 7s linear infinite}
    .streak{stroke-dasharray:3 150;animation:travel 6s linear infinite}
    .sweep{animation:scan 8s ease-in-out infinite}
    .core{transform-origin:900px 250px;animation:core 14s linear infinite}
    @keyframes warp{0%{transform:scale(.32);opacity:0}15%{opacity:.65}85%{opacity:.3}100%{transform:scale(1.65);opacity:0}}
    @keyframes travel{to{stroke-dashoffset:-306}}
    @keyframes scan{0%,100%{transform:translateX(0);opacity:0}15%,85%{opacity:.5}50%{transform:translateX(1090px);opacity:.2}}
    @keyframes core{to{transform:rotate(360deg)}}
    @media(prefers-reduced-motion:reduce){.tunnel,.streak,.sweep,.core{animation:none!important}.tunnel{opacity:.3}}
    </style>"""
    s+='<circle cx="900" cy="250" r="280" fill="url(#halo)"/>'
    s+=t(48,44,'REALONURGUL',14,'var(--accent)','class="mono"')
    s+='<path d="M48 66H1152M48 434H1152" stroke="var(--line)"/>'
    s+=t(44,227,'ONUR',152,'var(--fg)','font-weight="900" letter-spacing="-9"')
    s+=t(48,325,'GUL.',110,'var(--fg)','font-weight="900" letter-spacing="-6"')
    s+=t(52,381,'i code occasionally.',24,'var(--muted)')
    s+='<g clip-path="url(#field)">'
    for i in range(72):
        a=i*math.pi/36
        x=900+math.cos(a)*57;y=250+math.sin(a)*57
        xx=900+math.cos(a)*340;yy=250+math.sin(a)*250
        s+=f'<path class="streak" d="M{x:.2f} {y:.2f}L{xx:.2f} {yy:.2f}" fill="none" stroke="var(--accent)" stroke-width="{1.5 if i%4==0 else .6}" opacity="{.8 if i%4==0 else .35}" style="animation-delay:-{i*.19:.2f}s;animation-duration:{4+i%5}s"/>'
    for i in range(9):
        s+=f'<ellipse class="tunnel" cx="900" cy="250" rx="170" ry="126" fill="none" stroke="var(--accent)" stroke-width=".7" style="animation-delay:-{i*7/9:.3f}s"/>'
    s+='<circle cx="900" cy="250" r="54" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.5"/><circle cx="900" cy="250" r="64" fill="none" stroke="var(--line)"/>'
    s+='<g class="core"><circle cx="900" cy="250" r="45" fill="none" stroke="var(--accent)" stroke-width="2" stroke-dasharray="36 105"/><path d="M900 221V233M900 267V279M871 250H883M917 250H929" stroke="var(--fg)"/></g></g>'
    s+='<rect class="sweep" x="50" y="67" width="1" height="366" fill="var(--accent)" opacity=".3"/>'
    s+=t(48,469,'HELLO, WORLD.',12,extra='class="mono"')
    s+=t(1152,469,'ALWAYS IN MOTION',12,'var(--accent)','text-anchor="end" class="mono"')
    return svg(s,495,theme,'Onur Gul. i code occasionally. Animated starfield.')

def sculpture(theme):
    total=CAL['totalContributions']; active=sum(d['contributionCount']>0 for d in DAYS)
    s=t(48,48,'THE WORK HAS A SHAPE.',24,'var(--fg)','font-weight="700"')+t(48,77,'A CONTRIBUTION FINGERPRINT / EVERY SPOKE IS ONE DAY',12,extra='class="mono"')
    s+='<circle cx="350" cy="310" r="230" fill="url(#halo)"/>'
    s+=orbit(350,310,205)
    for i,d in enumerate(DAYS):
        a=2*math.pi*i/len(DAYS)-math.pi/2;c=d['contributionCount'];r=112;end=r+8+math.log1p(c)*22
        x=350+math.cos(a)*r;y=310+math.sin(a)*r;xx=350+math.cos(a)*end;yy=310+math.sin(a)*end
        s+=f'<path d="M{x:.2f} {y:.2f}L{xx:.2f} {yy:.2f}" stroke="var(--accent)" stroke-width="{1.8 if c else .7}" opacity="{.9 if c else .18}"><title>{d["date"]}: {c} contributions</title></path>'
    s+='<circle cx="350" cy="310" r="95" fill="var(--bg)" stroke="var(--line)"/>'
    s+=t(350,309,total,44,'var(--fg)','text-anchor="middle" font-weight="700"')+t(350,335,'CONTRIBUTIONS',11,extra='text-anchor="middle" class="mono"')
    s+=t(683,178,'A YEAR IN ORBIT',12,'var(--accent)','class="mono"')
    s+=t(680,245,str(active),62,'var(--fg)','font-weight="700"')+t(683,277,'days with contributions',18)
    s+=t(683,326,'More work. Longer spokes.',22,'var(--fg)')
    s+=t(683,358,'Quiet days stay in the structure.',18)
    s+=t(683,405,'Rolling GitHub contribution calendar.',15)
    s+=t(683,432,'Aggregate counts; no private repository details.',15)
    s+='<path d="M48 557H1152" stroke="var(--line)"/>'
    s+=t(48,587,f'{DAYS[0]["date"]} / {DAYS[-1]["date"]}',12,extra='class="mono"')+t(1152,587,'REFRESHED DAILY / GITHUB ACTIONS',12,'var(--accent)','text-anchor="end" class="mono"')
    return svg(s,615,theme,'Contribution sculpture: '+str(total)+' contributions across '+str(active)+' active days')

PROJECTS=[('heart-murmur','HEART / MURMUR','Listening for the signal.','Machine learning on cardiac auscultation data.','PYTHON / MACHINE LEARNING'),('rideshare-uni','RIDESHARE / UNI','Better together.','Ridesharing for university students.','TYPESCRIPT / WEB'),('dodecordle','DODECORDLE','Twelve words. One brain.','A twelve-board take on Wordle.','TYPESCRIPT / GAME')]
def project(i,theme):
    name,title,tag,desc,stack=PROJECTS[i]
    s=t(40,44,stack,12,'var(--accent)','class="mono"')+t(40,103,title,32,'var(--fg)','font-weight="800"')
    s+=t(40,143,tag,20,'var(--fg)')+t(40,176,desc,16)
    if i==0:
        s+='<path d="M730 141H785L800 116L817 170L839 61L864 203L886 118L904 141H1150" fill="none" stroke="var(--accent)" stroke-width="3"/><circle class="pulse" cx="864" cy="203" r="5" fill="var(--fg)"/>'
    elif i==1:
        s+='<path d="M760 187C760 70 925 210 925 90S1090 100 1120 55" fill="none" stroke="var(--accent)" stroke-width="3" stroke-dasharray="5 6"/>'
        for x,y in [(760,187),(925,90),(1120,55)]:s+=f'<circle cx="{x}" cy="{y}" r="13" fill="var(--bg)" stroke="var(--accent)"/><circle cx="{x}" cy="{y}" r="4" fill="var(--fg)"/>'
    else:
        for k in range(12):
            x=780+(k%4)*82;y=54+(k//4)*53
            s+=f'<rect x="{x}" y="{y}" width="66" height="39" rx="3" fill="var(--accent)" opacity="{.2+(k%4)*.2}"/>'
            s+=t(x+33,y+26,'CODE'[k%4],18,'var(--fg)','text-anchor="middle" font-weight="700"')
    s+='<path d="M40 216H1160" stroke="var(--line)"/>'+t(40,246,'EXPLORE THE SOURCE',11,extra='class="mono"')
    return svg(s,270,theme,title+' — '+desc)

def activity(theme):
    rows=[r for r in U['repositories']['nodes'] if r['url'].startswith('https://github.com/RealOnurGul/') and r['name']!='RealOnurGul' and not r['isFork']][:3]
    s=t(48,48,'TRANSMISSION LOG',14,'var(--accent)','class="mono"')+t(1152,48,'RECENT PUBLIC REPOSITORY PUSHES',12,extra='text-anchor="end" class="mono"')
    for i,r in enumerate(rows):
        y=103+i*60;s+='<path d="M48 '+str(y-29)+'H1152" stroke="var(--line)"/>'
        s+=t(48,y,r['name'],22,'var(--fg)','font-weight="700"')+t(1152,y,r['pushedAt'][:10],15,extra='text-anchor="end" class="mono"')
    return svg(s,265,theme,'Recent public repository pushes: '+', '.join(r['name'] for r in rows))
def picture(asset,alt):
    return f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="assets/{asset}-dark.svg">\n  <source media="(prefers-color-scheme: light)" srcset="assets/{asset}-light.svg">\n  <img alt="{html.escape(alt,quote=True)}" src="assets/{asset}-dark.svg" width="1200">\n</picture>'
def main():
    (ROOT/'assets').mkdir(exist_ok=True)
    for theme in ('dark','light'):
        (ROOT/'assets'/f'hero-{theme}.svg').write_text(hero(theme))
    readme=picture('hero','Onur Gul. i code occasionally. Animated starfield.')+'\n\n'
    readme+='![Profile views](https://komarev.com/ghpvc/?username=RealOnurGul&color=ff743d&style=flat)\n'
    (ROOT/'README.md').write_text(readme)
if __name__=='__main__':main()
