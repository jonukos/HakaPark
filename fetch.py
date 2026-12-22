"""Hakee tapahtumat (schema.org JSON-LD) ja kirjoittaa events.json."""
import json, re, datetime as dt, urllib.request

SOURCES = ["https://www.lippu.fi/city/tampere-112/venue/tampereen-jaahalli-hakametsa-18947/"]

def walk(x):
    if isinstance(x, dict):
        if x.get("startDate") and x.get("name"): yield x
        for v in x.values(): yield from walk(v)
    elif isinstance(x, list):
        for v in x: yield from walk(v)

events, errors = {}, []
for url in SOURCES:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
        found = 0
        for block in re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>', html, re.S):
            for e in walk(json.loads(block)):
                s, end = e["startDate"], e.get("endDate", "")
                # 00:00 / 23:59 / pelkkä päivä = kellonaika ei tiedossa
                if len(s) == 10 or s[11:16] in ("00:00", "23:59"):
                    item = {"title": e["name"], "date": s[:10], "until": (end or s)[:10]}
                else:
                    item = {"title": e["name"], "start": s}
                    if end[11:16] not in ("", "00:00", "23:59"): item["end"] = end
                events[(e["name"], s)] = item
                found += 1
        if not found: errors.append("Ei tapahtumia: " + url)
    except Exception as ex:
        errors.append(f"{url}: {ex}")

# Virheessä vanha data jää voimaan
old = json.load(open("events.json", encoding="utf-8"))
ok = not errors
out = {"updated": dt.datetime.now(dt.timezone.utc).isoformat() if ok else old["updated"],
       "errors": errors, "events": list(events.values()) if ok else old["events"]}
json.dump(out, open("events.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(events), errors)
