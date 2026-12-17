#!/usr/bin/env python3
"""Controleert alle tegel-links in links.json en schrijft een rapport in Markdown.

Gebruik: python3 linkcheck.py links.json rapport.md
Alleen standaardbibliotheek. Wijzigt niets aan links.json.
"""
import json, socket, ssl, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/131.0 Safari/537.36')
TIMEOUT = 20
DOOD = {404, 410}                   # pagina bestaat niet (meer)
GEBLOKKEERD = {401, 403, 405, 406, 429, 451, 999}  # site weigert robots of vraagt inloggen


def probeer(url, methode):
    req = urllib.request.Request(url, method=methode, headers={
        'User-Agent': UA, 'Accept': 'text/html,*/*;q=0.8', 'Accept-Language': 'nl,en;q=0.8'})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return r.status, r.geturl(), ''
    except urllib.error.HTTPError as e:
        return e.code, url, ''
    except urllib.error.URLError as e:
        reden = e.reason
        if isinstance(reden, socket.gaierror):
            return None, url, 'domein bestaat niet (DNS)'
        if isinstance(reden, ssl.SSLError):
            return None, url, f'certificaatfout: {reden}'
        return None, url, f'geen verbinding: {reden}'
    except (TimeoutError, socket.timeout):
        return None, url, 'geen antwoord binnen 20 s'
    except Exception as e:  # noqa: BLE001
        return None, url, f'{type(e).__name__}: {e}'


def controleer(tegel):
    url = tegel['url']
    status, eind, fout = probeer(url, 'GET')
    if status is None or status >= 500:
        time.sleep(5)  # één herkansing bij tijdelijke storing
        status, eind, fout = probeer(url, 'GET')
    if status is None:
        soort = 'dood' if 'DNS' in fout else 'onbereikbaar'
    elif status in DOOD:
        soort = 'dood'
    elif status >= 500:
        soort = 'onbereikbaar'
    elif status in GEBLOKKEERD or status >= 400:
        soort = 'geblokkeerd'
    else:
        soort = 'ok'
    return {**tegel, 'status': status, 'eind': eind, 'fout': fout, 'soort': soort}


def main(bron, uit):
    data = json.load(open(bron, encoding='utf-8'))
    tegels = [{'thema': th.get('name', ''), 'naam': t.get('name', ''), 'url': t['url']}
              for th in data.get('themes', []) for t in th.get('tiles', [])
              if str(t.get('url', '')).startswith(('http://', 'https://'))]
    with ThreadPoolExecutor(12) as pool:
        res = list(pool.map(controleer, tegels))
    tel = {s: sum(r['soort'] == s for r in res) for s in ('ok', 'dood', 'onbereikbaar', 'geblokkeerd')}
    nu = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    regels = [f'Automatische controle van {len(res)} links in `links.json` op {nu}.', '',
              f"**Dood: {tel['dood']}** · onbereikbaar: {tel['onbereikbaar']} · "
              f"geblokkeerd/inloggen: {tel['geblokkeerd']} · ok: {tel['ok']}", '']
    uitleg = {
        'dood': 'Dood (404/410 of domein bestaat niet): waarschijnlijk vervangen of verwijderen',
        'onbereikbaar': 'Onbereikbaar (time-out, verbindingsfout of 5xx, ook na herkansing): kan tijdelijk zijn of alleen binnen een netwerk werken',
        'geblokkeerd': 'Geblokkeerd (401/403/429 e.d.): site weigert robots of vraagt inloggen; zegt niets over of de link werkt',
    }
    for soort in ('dood', 'onbereikbaar', 'geblokkeerd'):
        rijen = [r for r in res if r['soort'] == soort]
        if not rijen:
            continue
        regels += [f'### {uitleg[soort]}', '', '| Groep | Tegel | Link | Uitkomst |', '|---|---|---|---|']
        for r in sorted(rijen, key=lambda r: (r['thema'], r['naam'])):
            uitkomst = r['fout'] or f"HTTP {r['status']}"
            naam = r['naam'].replace('|', '/')
            regels.append(f"| {r['thema']} | {naam} | {r['url']} | {uitkomst} |")
        regels.append('')
    omgeleid = [r for r in res if r['soort'] == 'ok' and r['eind'].split('#')[0].rstrip('/') != r['url'].split('#')[0].rstrip('/')]
    if omgeleid:
        regels += ['<details><summary>Doorverwezen naar een ander adres (' + str(len(omgeleid)) + ')</summary>', '',
                   '| Tegel | Link | Komt uit op |', '|---|---|---|']
        regels += [f"| {r['naam'].replace('|', '/')} | {r['url']} | {r['eind']} |" for r in omgeleid]
        regels += ['', '</details>', '']
    open(uit, 'w', encoding='utf-8').write('\n'.join(regels))
    print('\n'.join(regels[:4]))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
