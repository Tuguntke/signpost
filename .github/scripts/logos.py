#!/usr/bin/env python3
"""Zoekt een logo voor elke tegel in links.json die nog geen `icon` heeft.

Gebruik: python3 logos.py links.json
- Bestaat icons/f-<host>.webp (of .png/.svg) al, dan wordt dat gebruikt.
- Anders leest het script de pagina van de tegel (en zo nodig de hoofdsite) en kiest het
  beste logo uit: apple-touch-icon, de iconen in het webmanifest, <link rel="icon">,
  daarna /apple-touch-icon.png en /favicon.ico. Het logo komt als icons/f-<host>.webp
  (maximaal 128 pixels) of als SVG in de repo, en de tegel krijgt "icon".
- Niets gevonden: de host komt in .github/logos-niet-gevonden.json en wordt pas na
  7 dagen opnieuw geprobeerd.
- Heeft zo'n nieuwe tegel nog geen `desc` (korte beschrijving), dan neemt het script de
  omschrijving van de pagina over (<meta name="description"> of og:description), ingekort tot
  120 tekens.
Wijzigt in links.json alleen de velden "icon" en "desc" van tegels die er nog geen icon hebben.
"""
import io, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from html.parser import HTMLParser

from PIL import Image

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/131.0 Safari/537.36')
TIMEOUT = 15
MAX_BYTES = 2_000_000
DOEL = 128            # pixels; groter wordt verkleind
GOED_GENOEG = 96      # stop met zoeken bij een logo van minstens deze maat
OPNIEUW = 7 * 86400   # niet gevonden: na 7 dagen opnieuw proberen
MISSERS = '.github/logos-niet-gevonden.json'


def haal(url, accept='*/*'):
    req = urllib.request.Request(url, headers={
        'User-Agent': UA, 'Accept': accept, 'Accept-Language': 'nl,en;q=0.8'})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        data = r.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError('te groot')
        return r.geturl(), r.headers.get('Content-Type', ''), data


class Koppen(HTMLParser):
    """Verzamelt <link rel=...> uit de pagina."""
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag != 'link':
            return
        a = {k.lower(): (v or '') for k, v in attrs}
        rel = set(a.get('rel', '').lower().split())
        if a.get('href'):
            self.links.append((rel, a['href'], a.get('sizes', ''), a.get('type', '')))


class Meta(HTMLParser):
    """Verzamelt de omschrijving uit <meta name=description> en og:/twitter:description."""
    def __init__(self):
        super().__init__()
        self.found = {}

    def handle_starttag(self, tag, attrs):
        if tag != 'meta':
            return
        a = {k.lower(): (v or '') for k, v in attrs}
        key = (a.get('name') or a.get('property') or '').lower()
        if key in ('description', 'og:description', 'twitter:description') and a.get('content', '').strip():
            self.found.setdefault(key, a['content'])


def kort(tekst, n=120):
    tekst = re.sub(r'\s+', ' ', tekst).strip()
    if len(tekst) <= n:
        return tekst
    return re.sub(r'\s+\S*$', '', tekst[:n - 1]).rstrip(' ,.;:-') + '…'


def beschrijving(url):
    """Korte omschrijving van de pagina, of ''."""
    try:
        _, typ, data = haal(url, 'text/html,*/*;q=0.8')
    except Exception:  # noqa: BLE001
        return ''
    if 'html' not in typ and b'<html' not in data[:5000].lower():
        return ''
    p = Meta()
    try:
        p.feed(data.decode('utf-8', 'replace'))
    except Exception:  # noqa: BLE001 - kapotte html: neem wat er is
        pass
    for key in ('description', 'og:description', 'twitter:description'):
        if p.found.get(key):
            return kort(p.found[key])
    return ''


def vul_beschrijving(t):
    """Zet desc bij een tegel zonder desc. True als er iets is gezet."""
    if t.get('desc'):
        return False
    d = beschrijving(t['url'])
    if d:
        t['desc'] = d
        print(f'beschrijving: {t["name"]} -> {d}')
        return True
    return False


def maat(sizes):
    """'180x180' -> 180, 'any' -> 512, onbekend -> 0."""
    if 'any' in sizes.lower():
        return 512
    getallen = [int(m.group(1)) for m in re.finditer(r'(\d+)x\d+', sizes)]
    return max(getallen) if getallen else 0


def kandidaten(pagina_url, html):
    """Logo-adressen uit de pagina, beste eerst."""
    p = Koppen()
    try:
        p.feed(html)
    except Exception:  # noqa: BLE001 - kapotte html: neem wat er is
        pass
    uit = []
    for rel, href, sizes, typ in p.links:
        url = urllib.parse.urljoin(pagina_url, href)
        if not url.startswith(('https://', 'http://')):
            continue
        if rel & {'apple-touch-icon', 'apple-touch-icon-precomposed'}:
            uit.append((3, maat(sizes) or 180, url))
        elif 'icon' in rel and 'mask-icon' not in rel:
            svg = 'svg' in typ or url.lower().split('?')[0].endswith('.svg')
            uit.append((2, 512 if svg else maat(sizes), url))
        elif 'manifest' in rel:
            uit.extend(manifest_iconen(url))
    # groot genoeg eerst; daarbinnen apple-touch-icon, dan <link rel=icon>, dan manifest (vaak met veel witruimte)
    uit.sort(key=lambda k: (k[1] < GOED_GENOEG, -k[0], -k[1]))
    return [u for _, _, u in uit]


def manifest_iconen(url):
    try:
        basis, _, data = haal(url, 'application/manifest+json,application/json')
        m = json.loads(data.decode('utf-8', 'replace'))
    except Exception:  # noqa: BLE001
        return []
    uit = []
    for i in m.get('icons', []) if isinstance(m, dict) else []:
        if isinstance(i, dict) and i.get('src') and 'monochrome' not in str(i.get('purpose', '')):
            uit.append((1, maat(str(i.get('sizes', ''))), urllib.parse.urljoin(basis, i['src'])))
    return uit


def veilige_svg(data):
    t = data.decode('utf-8', 'replace')
    if len(data) > 200_000 or not re.search(r'<svg[\s>]', t[:2000], re.I):
        return None
    if re.search(r'<script|<foreignObject|\son\w+\s*=|javascript:|<image|xlink:href\s*=\s*["\'](?!#)|href\s*=\s*["\'](?!#)', t, re.I):
        return None
    return data


def afbeelding(url):
    """(soort, inhoud, maat) of None. soort is 'webp' of 'svg'."""
    try:
        _, typ, data = haal(url, 'image/*,*/*;q=0.5')
    except Exception:  # noqa: BLE001
        return None
    if 'svg' in typ or url.lower().split('?')[0].endswith('.svg') or data.lstrip()[:5] in (b'<?xml', b'<svg '):
        svg = veilige_svg(data)
        return ('svg', svg, 512) if svg else None
    try:
        im = Image.open(io.BytesIO(data))
        if getattr(im, 'format', '') == 'ICO':
            im = im.ico.getimage(max(im.ico.sizes(), key=lambda s: s[0] * s[1]))
        im.load()
    except Exception:  # noqa: BLE001
        return None
    im = im.convert('RGBA')
    w, h = im.size
    if min(w, h) < 16:
        return None
    if max(w, h) > DOEL:
        im.thumbnail((DOEL, DOEL), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=90, method=6)
    return ('webp', buf.getvalue(), min(w, h))


def hoofdsite(url):
    """https://mijn.ing.nl/login -> https://www.ing.nl/ (eenvoudig: laatste twee delen van de host)."""
    h = urllib.parse.urlsplit(url).hostname or ''
    delen = h.split('.')
    if len(delen) <= 2 or h.startswith('www.') and len(delen) == 3:
        return None
    return 'https://www.' + '.'.join(delen[-2:]) + '/'


def zoek(url):
    gezien, beste = set(), None
    for pagina in [url, hoofdsite(url)]:
        if not pagina:
            continue
        adressen = []
        try:
            echt, typ, data = haal(pagina, 'text/html,*/*;q=0.8')
            if 'html' in typ or b'<html' in data[:5000].lower():
                adressen = kandidaten(echt, data.decode('utf-8', 'replace'))
            basis = '{0.scheme}://{0.netloc}'.format(urllib.parse.urlsplit(echt))
        except urllib.error.HTTPError as e:
            basis = '{0.scheme}://{0.netloc}'.format(urllib.parse.urlsplit(e.url or pagina))
        except Exception:  # noqa: BLE001
            basis = '{0.scheme}://{0.netloc}'.format(urllib.parse.urlsplit(pagina))
        adressen += [basis + '/apple-touch-icon.png', basis + '/favicon.ico']
        for a in adressen:
            if a in gezien:
                continue
            gezien.add(a)
            r = afbeelding(a)
            if r and (not beste or r[2] > beste[2]):
                beste = r
            if beste and beste[2] >= GOED_GENOEG:
                return beste
    return beste


def host(url):
    h = (urllib.parse.urlsplit(url).hostname or '').lower()
    return h[4:] if h.startswith('www.') else h


def main(pad):
    with open(pad, encoding='utf-8') as f:
        d = json.load(f)
    try:
        with open(MISSERS, encoding='utf-8') as f:
            missers = json.load(f)
    except (OSError, ValueError):
        missers = {}
    nu, gewijzigd, nieuw = int(time.time()), False, []
    gevonden = {}  # host -> icon, zodat twee tegels van dezelfde site één bestand delen
    for th in d.get('themes', []):
        for t in th.get('tiles', []):
            if t.get('icon') or not str(t.get('url', '')).startswith(('https://', 'http://')):
                continue
            h = host(t['url'])
            if not re.fullmatch(r'[a-z0-9.-]+', h or ''):
                continue
            icon = gevonden.get(h)
            if not icon:  # al een logo van deze site (of van de hoofdsite) in icons/?
                hs = host(hoofdsite(t['url']) or '')
                for naam in dict.fromkeys(n for n in (h, 'www.' + h, hs, 'www.' + hs) if n and n != 'www.'):
                    for ext in ('webp', 'png', 'svg'):
                        if not icon and os.path.exists(f'icons/f-{naam}.{ext}'):
                            icon = f'icons/f-{naam}.{ext}'
            if not icon:
                if nu - missers.get(h, 0) < OPNIEUW:
                    continue
                r = zoek(t['url'])
                if not r:
                    missers[h] = nu
                    print(f'geen logo: {t["name"]} ({h})')
                    gewijzigd = vul_beschrijving(t) or gewijzigd
                    continue
                icon = f'icons/f-{h}.{r[0]}'
                with open(icon, 'wb') as f:
                    f.write(r[1])
                nieuw.append(icon)
            missers.pop(h, None)
            gevonden[h] = icon
            t['icon'] = icon
            vul_beschrijving(t)
            gewijzigd = True
            print(f'logo: {t["name"]} -> {icon}')
    if gewijzigd:
        with open(pad, 'w', encoding='utf-8') as f:
            f.write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
    with open(MISSERS, 'w', encoding='utf-8') as f:
        f.write(json.dumps(missers, indent=1, sort_keys=True) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else 'links.json'))
