"""Miniatures YouTube de la chaîne TECH EXPLIQUÉE (API YouTube Data v3, OAuth).
Accès dans le doc du Project claude.ai "voix/youtube_oauth.txt" (CLIENT_ID, CLIENT_SECRET, REFRESH_TOKEN) :
le copier dans un fichier local hors du repo, par ex. /home/claude/yt_oauth.txt. Ne jamais committer ces valeurs.

usage:
  python3 yt_thumb.py <fichier_oauth> list [n]                 -> dernières vidéos : id, date, titre, durée
  python3 yt_thumb.py <fichier_oauth> set <videoId> <image>    -> met la miniature (JPG/PNG 1280x720 conseillé, < 2 Mo)
"""
import sys, json, urllib.request, urllib.parse, mimetypes

def creds(p):
    d = {}
    for l in open(p):
        if '=' in l: k, v = l.strip().split('=', 1); d[k] = v
    return d

def token(c):
    data = urllib.parse.urlencode({'client_id': c['CLIENT_ID'], 'client_secret': c['CLIENT_SECRET'],
                                   'refresh_token': c['REFRESH_TOKEN'], 'grant_type': 'refresh_token'}).encode()
    return json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', data))['access_token']

def api(at, url, data=None, ctype=None):
    h = {'Authorization': 'Bearer ' + at}
    if ctype: h['Content-Type'] = ctype
    return json.load(urllib.request.urlopen(urllib.request.Request(url, data=data, headers=h)))

c = creds(sys.argv[1]); at = token(c); cmd = sys.argv[2]
if cmd == 'list':
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 20
    ch = api(at, 'https://www.googleapis.com/youtube/v3/channels?part=contentDetails&mine=true')
    up = ch['items'][0]['contentDetails']['relatedPlaylists']['uploads']
    pl = api(at, f'https://www.googleapis.com/youtube/v3/playlistItems?part=contentDetails&maxResults={min(n,50)}&playlistId={up}')
    ids = ','.join(i['contentDetails']['videoId'] for i in pl['items'])
    for v in api(at, f'https://www.googleapis.com/youtube/v3/videos?part=snippet,contentDetails,statistics&id={ids}')['items']:
        print(v['id'], v['snippet']['publishedAt'][:10], v['contentDetails']['duration'], v['statistics'].get('viewCount'), v['snippet']['title'])
elif cmd == 'set':
    vid, img = sys.argv[3], sys.argv[4]
    r = api(at, f'https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}&uploadType=media',
            data=open(img, 'rb').read(), ctype=mimetypes.guess_type(img)[0] or 'image/png')
    print('OK', r['items'][0]['default']['url'])
