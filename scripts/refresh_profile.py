#!/usr/bin/env python3
"""Refresh public repository metadata and aggregate contribution calendar.

Requires GH_TOKEN (Actions uses the repository GITHUB_TOKEN). The GraphQL query
explicitly restricts repository metadata to PUBLIC repositories. The calendar
contains dates/counts/colors only, including anonymous contributions the profile
owner elected to display. No commit messages, private repo names, or events are
queried. The data file keeps GitHub's GraphQL {data: {user: ...}} shape.

An API failure exits before replacing existing data or rendering artwork.
"""
import datetime
import json
import os
from pathlib import Path
import subprocess
import sys
import urllib.request
ROOT=Path(__file__).resolve().parents[1]
QUERY='''{ user(login:"RealOnurGul") {
  name bio url websiteUrl
  pinnedItems(first:6, types:REPOSITORY) { nodes { ... on Repository {
    name description url homepageUrl primaryLanguage { name color } stargazerCount
  } } }
  contributionsCollection { contributionCalendar { totalContributions weeks {
    contributionDays { date contributionCount color }
  } } }
  repositories(first:50, privacy:PUBLIC, ownerAffiliations:OWNER,
    orderBy:{field:PUSHED_AT,direction:DESC}) { nodes {
    name description url homepageUrl isFork isArchived stargazerCount pushedAt
    primaryLanguage { name color }
  } }
} }'''
def main():
    token=os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    if not token:raise RuntimeError('GH_TOKEN or GITHUB_TOKEN is required; existing artwork retained.')
    request=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':QUERY}).encode(),headers={'Authorization':'Bearer '+token,'Content-Type':'application/json','User-Agent':'onur-mission-control'})
    with urllib.request.urlopen(request,timeout=40) as response:payload=json.load(response)
    if payload.get('errors'):raise RuntimeError('GitHub GraphQL returned errors; existing artwork retained.')
    u=payload['data']['user'];cal=u['contributionsCollection']['contributionCalendar']
    days=[d for w in cal['weeks'] for d in w['contributionDays']]
    if len(days)<350 or any(not isinstance(d['contributionCount'],int) for d in days):
        raise RuntimeError('Invalid contribution calendar; existing artwork retained.')
    names={r['name'] for r in u['repositories']['nodes']}
    if not {'heart-murmur','rideshare-uni','dodecordle'}<=names:
        raise RuntimeError('Featured public repository metadata missing; existing artwork retained.')
    # Stable content: no fetch timestamp means no empty daily commit when data is unchanged.
    path=ROOT/'data/profile.json';temporary=path.with_suffix('.tmp')
    temporary.write_text(json.dumps({'data':{'user':u}},indent=2)+'\n');temporary.replace(path)
    subprocess.run([sys.executable,str(ROOT/'scripts/render_profile.py')],check=True,cwd=ROOT)
    print('Refreshed aggregate calendar and public project artwork.')
if __name__=='__main__':main()
