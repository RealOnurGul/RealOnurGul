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
LAB='https://onur-mission-control.onurgul.chatgpt.site'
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
    s='<circle cx="928" cy="265" r="300" fill="url(#halo)"/>'
    s+=t(48,46,'ONUR / MISSION CONTROL',14,'var(--accent)','class="mono"')
    s+=t(1152,46,'INDEPENDENT EXPLORATION',12,extra='text-anchor="end" class="mono"')
    s+='<path d="M48 68H1152" stroke="var(--line)"/>'
    s+=t(44,211,'ONUR',144,'var(--fg)','font-weight="900" letter-spacing="-9"')
    s+=t(48,285,'GUL.',84,'var(--fg)','font-weight="900" letter-spacing="-4"')
    s+=t(52,338,'i code occasionally.',25,'var(--muted)')
    s+=t(52,384,'SOFTWARE / EXPERIMENTS / THINGS THAT SHIP',12,'var(--accent)','class="mono"')
    s+=orbit(920,253,153)+orbit(920,253,112)
    s+='<g class="spin"><ellipse cx="920" cy="253" rx="190" ry="66" transform="rotate(-32 920 253)" fill="none" stroke="var(--accent)" stroke-width="1.3"/><circle cx="1081" cy="153" r="7" fill="var(--accent)"/></g>'
    s+='<circle cx="920" cy="253" r="73" fill="var(--bg)" stroke="var(--accent)"/><path d="M885 277L907 228L925 270L947 228L965 277" fill="none" stroke="var(--fg)" stroke-width="3"/><path d="M920 83V100M920 406V423M750 253H767M1073 253H1090" stroke="var(--accent)"/>'
    s+=t(920,446,'BUILD. BREAK. FIGURE IT OUT.',11,'var(--muted)','text-anchor="middle" class="mono"')
    s+='<path d="M48 470H1152" stroke="var(--line)"/>'
    s+=t(48,503,'REAL PROJECTS. OPEN SOURCE. PERMANENT CURIOSITY.',12,extra='class="mono"')
    s+=t(1152,503,'ENTER THE LAB BELOW',12,'var(--accent)','text-anchor="end" class="mono"')
    return svg(s,530,theme,'Onur Gul — Mission Control. i code occasionally.')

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
        for name,content in [('hero',hero(theme)),('contributions',sculpture(theme)),('activity',activity(theme))]+[(p[0],project(i,theme)) for i,p in enumerate(PROJECTS)]:
            (ROOT/'assets'/f'{name}-{theme}.svg').write_text(content)
    readme=picture('hero','Onur Gul — Mission Control. i code occasionally.')+'\n\n'
    readme+=f'<p align="center"><a href="{LAB}"><strong>ENTER THE INTERACTIVE LAB</strong></a> · <a href="https://onurgul.ca">PERSONAL SITE</a> · <a href="https://github.com/RealOnurGul?tab=repositories">ALL REPOSITORIES</a></p>\n\n'
    readme+='I build software, follow interesting problems, and learn by making things. Explore a few experiments below—or enter the lab and pull the universe around.\n\n'
    for name,title,tag,desc,stack in PROJECTS:
        r=REPOS[name]
        readme+=f'<a href="{r["url"]}">\n'+picture(name,title+' — '+desc)+'\n</a>\n\n'
        readme+=f'**[{name}]({r["url"]})** — {desc}'
        if r.get('homepageUrl'):readme+=f' [Open demo]({r["homepageUrl"]})'
        readme+='\n\n'
    readme+=picture('contributions',f'{CAL["totalContributions"]} contributions in the rolling GitHub calendar. Each radial spoke represents one day; longer spokes mean more activity.')+'\n\n'
    readme+='The sculpture grows from my GitHub contribution calendar. Every spoke is a day; its length follows the contribution count. Regenerated daily from aggregate profile data.\n\n'
    readme+=picture('activity','Recent public repository pushes, updated daily.')+'\n\n'
    readme+='[Browse recent public work](https://github.com/RealOnurGul?tab=repositories&sort=updated)\n\n'
    readme+='<details>\n<summary>Inside mission control</summary>\n\nThe profile artwork is hand-built, self-contained SVG with native animation, light/dark variants, and reduced-motion support. No embedded scripts. A Python generator turns GitHub calendar data into the orbital sculpture.\n\n- [Rendering engine](scripts/render_profile.py)\n- [Daily data refresh](scripts/refresh_profile.py)\n- [Automation](.github/workflows/refresh-profile.yml)\n\nThe interactive lab is a separate website. README art is visual; the links below each project remain accessible as ordinary text. Profile views count badge requests, including repeats.\n\n</details>\n\n'
    readme+='![Profile views](https://komarev.com/ghpvc/?username=RealOnurGul&color=ff743d&style=flat)\n'
    (ROOT/'README.md').write_text(readme)
if __name__=='__main__':main()
