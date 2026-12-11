"""Outliers Shorts YouTube en français (remplace vidiq_outliers quand vidIQ n'a plus de crédits).
usage: python3 yt_outliers.py <CLE_API_YOUTUBE> [heures=48] [requete1,requete2,...]
La clé est dans le doc du Project claude.ai "voix/cle_youtube.txt" (ligne CLE=...). Ne jamais la committer.
Coût : ~100 unités par requête de recherche + ~2 par lot de stats (quota gratuit : 10 000 / jour).
Score = vues / abonnés de la chaîne (comme le « breakout score » de vidIQ) ; vph = vues par heure depuis la sortie."""
import sys, json, re, urllib.request, urllib.parse, datetime as dt
FR = re.compile(r"\b(le|la|les|des|une|est|pour|pas|qui|que|ton|ta|tes|ça|avec|dans|sur|arnaque|piratage|faille)\b|[éèêàùç]", re.I)
def is_fr(sn):
    lang = (sn.get('defaultAudioLanguage') or sn.get('defaultLanguage') or '').lower()
    if lang: return lang.startswith('fr')
    return len(FR.findall(sn['title'])) >= 2

KEY = sys.argv[1]
HOURS = int(sys.argv[2]) if len(sys.argv) > 2 else 48
QUERIES = sys.argv[3].split(',') if len(sys.argv) > 3 else [
    'arnaque', 'intelligence artificielle', 'ChatGPT', 'piratage hacker', 'cybersécurité', 'iPhone Android mise à jour']
API = 'https://www.googleapis.com/youtube/v3/'

def get(ep, **p):
    p['key'] = KEY
    with urllib.request.urlopen(API + ep + '?' + urllib.parse.urlencode(p), timeout=30) as r:
        return json.load(r)

now = dt.datetime.now(dt.timezone.utc)
after = (now - dt.timedelta(hours=HOURS)).strftime('%Y-%m-%dT%H:%M:%SZ')
ids = {}
for q in QUERIES:
    d = get('search', part='snippet', type='video', videoDuration='short', relevanceLanguage='fr',
            regionCode='FR', q=q, order='viewCount', maxResults=25, publishedAfter=after)
    for it in d.get('items', []):
        ids.setdefault(it['id']['videoId'], q)

vids = []
L = list(ids)
for i in range(0, len(L), 50):
    vids += get('videos', part='snippet,statistics,contentDetails', id=','.join(L[i:i + 50]))['items']
chans = {}
C = list({v['snippet']['channelId'] for v in vids})
for i in range(0, len(C), 50):
    for c in get('channels', part='statistics', id=','.join(C[i:i + 50]))['items']:
        chans[c['id']] = int(c['statistics'].get('subscriberCount', 0) or 0)

rows = []
for v in vids:
    if not is_fr(v['snippet']): continue
    s = v['statistics']; views = int(s.get('viewCount', 0))
    subs = chans.get(v['snippet']['channelId'], 0)
    pub = dt.datetime.fromisoformat(v['snippet']['publishedAt'].replace('Z', '+00:00'))
    h = max((now - pub).total_seconds() / 3600, 1)
    rows.append({'score': round(views / max(subs, 100), 1), 'vues': views, 'vph': int(views / h), 'abonnes': subs,
                 'titre': v['snippet']['title'], 'chaine': v['snippet']['channelTitle'], 'requete': ids[v['id']],
                 'url': 'https://youtube.com/shorts/' + v['id']})
rows.sort(key=lambda r: (r['score'], r['vph']), reverse=True)
for r in rows[:30]:
    print(f"{r['score']:>7}x  {r['vues']:>8} vues  {r['vph']:>6} v/h  {r['abonnes']:>8} abo  [{r['requete']}] {r['titre'][:80]}  {r['url']}")
