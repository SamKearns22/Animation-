#!/usr/bin/env python3
"""MAP  wikifetch: NOT to be used (Sam, 1 Jan 2027: "Don't worry about Wikimedia. If you can't use it, don't"): source/photofind.py instead. (Open Wounds chat 39, Sam, 26 Nov: "You have solved the Wikimedia problem before in this project, try
again with that fix implemented"). Wikimedia answers a bare request with an error page and a fast one with 429 (too
many requests): the fix found in Ad-vanced Notice (notes/archive/ad-vanced-notice-handovers.md) was the API with a
User-Agent, one request every ~6 s. Kept here so every film gets it instead of finding it again.

    FIRST: is it one named person or place? If not, source/photofind.py has 167,000 described photos in the project and asks no website.
    python3 source/wikifetch.py sheet "WORDS" OUT_DIR [N]    the best way: ONE request finds N photos with their addresses and licences, then only the pictures are fetched
    python3 source/wikifetch.py search "WORDS" [N]          files on Commons matching WORDS (title, size, licence)
    python3 source/wikifetch.py get "File:NAME" OUT [WIDTH]  a WIDTH px thumbnail (default 500; the nearest size served) to OUT
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.error
import urllib.request

API = 'https://commons.wikimedia.org/w/api.php'
CONTACT = os.environ.get('PHOTO_CONTACT', '').strip()       # an email or a web page Sam has chosen to be known by: NEVER put one in here, and never use his own email unasked
UA = f'AnimationReferenceFetcher/1.1 ({CONTACT + "; " if CONTACT else ""}reference photos for drawing; low volume)'
#   Why we were refused in film after film (read 1 Jan 2027, mediawiki.org/wiki/Wikimedia_APIs/Rate_limits): a tool that does not say who runs it gets 10 requests a minute, and one that gives an email or a
#   full web page gets 200. Ours never said. Going slower never cured it: the first request of a batch was refused too (our cloud address is probably shared with others: not proved)
GAP = 6.0                                       # seconds between requests (429s otherwise)
THUMBS = (250, 330, 500, 960, 1280)             # the thumbnail widths Wikimedia serves (w.wiki/GHai, chat 39: the
#                                                 full file got a 429 telling us to use these; a thumb always)
_last = [0.0]


def _open(url, retry=False):
    wait = GAP - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        if e.code != 429 or retry:
            raise
        said = e.headers.get('retry-after') or ''   # Wikimedia says how long to wait (24 Dec: 41 s, where 30 failed)
        if not CONTACT:
            print('Wikimedia refused (too many requests): PHOTO_CONTACT is not set, so we get 10 a minute and not 200. For anything but a named person or place use source/photofind.py, which nobody can refuse', file=sys.stderr)
        time.sleep(min(int(said), 120) + 5 if said.isdigit() else 30)   # one slow retry, then stop
        return _open(url, retry=True)


def api(**q):
    q.update(format='json')
    return json.loads(_open(API + '?' + urllib.parse.urlencode(q)))


def search(words, n=10):
    r = api(action='query', list='search', srsearch=words, srnamespace=6, srlimit=n)
    return [x['title'] for x in r['query']['search']]


def info(title, width=None):
    q = dict(action='query', titles=title, prop='imageinfo', iiprop='url|size|extmetadata')
    if width:
        q['iiurlwidth'] = width
    p = list(api(**q)['query']['pages'].values())[0]['imageinfo'][0]
    m = p.get('extmetadata', {})
    return dict(url=p.get('thumburl') or p['url'], size=(p['width'], p['height']),
                licence=m.get('LicenseShortName', {}).get('value', '?'))


def get(title, out, width=500):
    width = min(THUMBS, key=lambda w: abs(w - (width or 500)))
    i = info(title, width)
    data = _open(i['url'])
    if data[:15].lstrip().lower().startswith((b'<!doctype', b'<html')):
        raise RuntimeError(f'{title}: Wikimedia sent an error page, not the file')
    open(out, 'wb').write(data)
    return i


def sheet(words, out, n=12, width=500):
    """N photos for one question: the names, addresses and licences all come in a single answer (it was two requests a picture)."""
    os.makedirs(out, exist_ok=True)
    P = api(action='query', generator='search', gsrsearch=words + ' filetype:bitmap', gsrnamespace=6, gsrlimit=n, prop='imageinfo', iiprop='url|extmetadata', iiurlwidth=width).get('query', {}).get('pages', {})
    with open(os.path.join(out, 'credits.txt'), 'w', encoding='utf-8') as f:
        for k, p in enumerate(sorted(P.values(), key=lambda p: p.get('index', 0))):
            i = p['imageinfo'][0]
            open(os.path.join(out, f'{k:02d}.jpg'), 'wb').write(_open(i['thumburl']))
            f.write(f"{k:02d} {p['title']} | {i['extmetadata'].get('LicenseShortName', {}).get('value', '?')} | {i['descriptionurl']}\n")
    return len(P)


if __name__ == '__main__':
    if sys.argv[1] == 'sheet':
        print(sheet(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 12), 'photos in', sys.argv[3])
    if sys.argv[1] == 'search':
        for t in search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 10):
            print(t)
    elif sys.argv[1] == 'get':
        i = get(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 500)
        print(sys.argv[3], i['size'], i['licence'])
