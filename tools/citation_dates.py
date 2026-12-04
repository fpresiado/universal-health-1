"""Per-host extraction of the date a page states for itself (replaces the generic pattern).

Hosts and fields read:
  nhs.uk            JSON-LD lastReviewed (latest entry) or dateModified; else 'Page last reviewed' text
  medlineplus.gov   visible 'Last updated <Month d, yyyy>'
  who.int           JSON-LD datePublished; else the date line under the title ('<Title> <d Month yyyy> Reading time')
  nice.org.uk       'Last updated: <d Month yyyy>' (guidance) or 'Last revised' (CKS)
  pubmed.ncbi.nlm.nih.gov  E-utilities esummary pubdate for the PMID in the URL

Output is a normalised date 'YYYY-MM-DD' (or 'YYYY-MM' / 'YYYY' when the page gives less precision) and the
method used, or 'NOT FOUND'. Pages are read from the cache directory when present, otherwise fetched with curl
(retries on 5xx or no response).

Usage:
  python3 tools/citation_dates.py --urls-json FILE [--cache DIR] [--out FILE]
  FILE is a JSON list of URLs. Without --out the result is printed as JSON lines.
"""
import argparse
import datetime
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import urllib.parse

MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec"


def norm_date(text):
    """Parse '28 July 2025', 'July 28, 2025', '2025-07-28', '2025 Jun 5', '2025 Jun', '2025'."""
    t = re.sub(r"\s+", " ", text.strip().rstrip(".,"))
    fmts = ["%d %B %Y", "%d %b %Y", "%B %d, %Y", "%b %d, %Y", "%Y-%m-%d", "%Y %b %d", "%Y %b", "%Y %B"]
    for f in fmts:
        try:
            d = datetime.datetime.strptime(t, f)
            if f in ("%Y %b", "%Y %B"):
                return d.strftime("%Y-%m")
            return d.strftime("%Y-%m-%d")
        except ValueError:
            pass
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", t)
    if m:
        return "-".join(m.groups())
    return None


def visible_text(raw):
    raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))


def jsonld_values(raw, key):
    # values of "key": "..." or "key": ["...", "..."] anywhere in the page (JSON-LD and embedded data)
    out = []
    for m in re.finditer(r'"%s"\s*:\s*(\[[^\]]*\]|"[^"]*")' % re.escape(key), raw):
        out += re.findall(r'"([^"]+)"', m.group(1))
    return out


def extract_nhs(raw, url):
    # JSON-LD holds dateModified (the page's own modification date) and lastReviewed as a list:
    # [last reviewed, next review due]. The next-review entry is a future date and is never used.
    mod = [v[:10] for v in jsonld_values(raw, "dateModified") if re.match(r"\d{4}-\d{2}-\d{2}", v)]
    rev = [v[:10] for v in jsonld_values(raw, "lastReviewed") if re.match(r"\d{4}-\d{2}-\d{2}", v)]
    if mod:
        return mod[0], "nhs JSON-LD dateModified"
    if rev:
        return rev[0], "nhs JSON-LD lastReviewed (first entry)"
    m = re.search(r"Page last reviewed:?\s*(\d{1,2} [A-Za-z]+ \d{4})", visible_text(raw))
    if m:
        return norm_date(m.group(1)), "nhs visible 'Page last reviewed'"
    return None, "nhs: none"


def extract_medlineplus(raw, url):
    m = re.search(r"Last updated (?:on )?(%s)\s+(\d{1,2}),?\s+(\d{4})" % MONTHS, visible_text(raw))
    if m:
        return norm_date(f"{m.group(1)} {m.group(2)}, {m.group(3)}"), "medlineplus 'Last updated'"
    return None, "medlineplus: none"


def extract_who(raw, url):
    m = re.search(r'"datePublished"\s*:\s*"(\d{4}-\d{2}-\d{2})', raw)
    if m:
        return m.group(1), "who JSON-LD datePublished"
    m = re.search(r"(\d{1,2} (?:%s) \d{4}) Reading time" % MONTHS, visible_text(raw))
    if m:
        return norm_date(m.group(1)), "who date line under title"
    return None, "who: none"


def extract_nice(raw, url):
    # The record 'published' field follows NICE's 'Published:' line (guidance date). 'Last updated:' is reported
    # separately as the alternative date and is not the comparison value.
    t = visible_text(raw)
    m = re.search(r"Published:?\s*(\d{1,2} (?:%s) \d{4})" % MONTHS, t)
    if m:
        return norm_date(m.group(1)), "nice 'Published:'"
    m = re.search(r"Last revised:?\s*(\d{1,2} (?:%s) \d{4})" % MONTHS, t)
    if m:
        return norm_date(m.group(1)), "nice CKS 'Last revised'"
    return None, "nice: none"


def nice_last_updated(raw):
    m = re.search(r"Last updated:?\s*(\d{1,2} (?:%s) \d{4})" % MONTHS, visible_text(raw))
    return norm_date(m.group(1)) if m else None


def extract_pubmed(url, fetch):
    m = re.search(r"/(\d{4,9})/?$", urllib.parse.urlparse(url).path)
    if not m:
        return None, "pubmed: no PMID"
    pmid = m.group(1)
    api = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=" + pmid
    body = fetch(api, cache_key=api)
    try:
        pd = json.loads(body)["result"][pmid]["pubdate"]
    except (ValueError, KeyError, TypeError):
        return None, "pubmed: esummary failed"
    return norm_date(pd) or pd, "pubmed E-utilities pubdate"


def host_key(url):
    h = (urllib.parse.urlparse(url).hostname or "").lower()
    if h.endswith("nhs.uk"):
        return "nhs"
    if h.endswith("medlineplus.gov"):
        return "medlineplus"
    if h.endswith("who.int"):
        return "who"
    if h.endswith("nice.org.uk"):
        return "nice"
    if h.endswith("pubmed.ncbi.nlm.nih.gov") or h.endswith("ncbi.nlm.nih.gov"):
        return "pubmed"
    return "other"


def make_fetch(cache_dir):
    def fetch(url, cache_key=None):
        key = hashlib.sha1((cache_key or url).encode()).hexdigest()[:12] + ".html"
        if cache_dir:
            fn = os.path.join(cache_dir, key)
            if os.path.exists(fn):
                return open(fn, encoding="utf-8", errors="replace").read()
        else:
            fn = None
        for _ in range(3):
            p = subprocess.run(["curl", "-s", "-L", "--max-redirs", "5", "-m", "60", url], capture_output=True, text=True)
            if p.returncode == 0 and p.stdout:
                if fn:
                    os.makedirs(os.path.dirname(fn), exist_ok=True)
                    open(fn, "w", encoding="utf-8").write(p.stdout)
                return p.stdout
        return ""
    return fetch


def extract_url(url, fetch):
    hk = host_key(url)
    if hk == "pubmed":
        d, how = extract_pubmed(url, fetch)
        return d, how, hk, None
    raw = fetch(url)
    fn = {"nhs": extract_nhs, "medlineplus": extract_medlineplus, "who": extract_who, "nice": extract_nice}.get(hk)
    if fn is None:
        return None, "no extractor for host", hk, None
    d, how = fn(raw, url)
    alt = None
    if hk == "nice":
        alt = nice_last_updated(raw)
    if hk == "nhs":
        rev = [v[:10] for v in jsonld_values(raw, "lastReviewed") if re.match(r"\d{4}-\d{2}-\d{2}", v)]
        alt = rev[0] if rev else None
    return d, how, hk, alt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--urls-json", required=True)
    ap.add_argument("--cache")
    ap.add_argument("--out")
    a = ap.parse_args()
    urls = json.load(open(a.urls_json, encoding="utf-8"))
    fetch = make_fetch(a.cache)
    rows = []
    for u in urls:
        d, how, hk, alt = extract_url(u, fetch)
        rows.append({"url": u, "host": hk, "date": d or "NOT FOUND", "method": how, "alt_date": alt})
    if a.out:
        json.dump(rows, open(a.out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    else:
        for r in rows:
            print(json.dumps(r, ensure_ascii=False))


if __name__ == "__main__":
    main()
