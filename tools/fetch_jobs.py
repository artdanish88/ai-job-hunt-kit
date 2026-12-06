"""AI Job Hunt Kit - fetch open roles from public company career boards (no login, no API key).
Supports Greenhouse, Ashby and Lever public job-board APIs. Standard library only (Python 3.9+).

usage:
  python tools/fetch_jobs.py                 # read targets.md + preferences.md, write results/<run-id>/candidates.json
  python tools/fetch_jobs.py --detail <url>  # print the plain-text description of one job (for drafting)

It only READS public job listings. It never applies, logs in or sends anything.
"""
import csv, datetime, html, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "ai-job-hunt-kit/1.0 (+personal job search)"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def text(h):
    h = re.sub(r"<(br|p|li|h\d)[^>]*>", "\n", html.unescape(h or ""), flags=re.I)
    return re.sub(r"\n{3,}", "\n\n", re.sub(r"<[^>]+>", "", h)).strip()


def board(kind, slug):
    """Return [{company, title, location, remote, url, posted, team}] for one board."""
    out = []
    if kind == "greenhouse":
        for j in get(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs").get("jobs", []):
            out.append(dict(title=j["title"], location=(j.get("location") or {}).get("name", ""), url=j["absolute_url"],
                            posted=(j.get("updated_at") or "")[:10], team=""))
    elif kind == "ashby":
        for j in get(f"https://api.ashbyhq.com/posting-api/job-board/{slug}").get("jobs", []):
            if not j.get("isListed", True):
                continue
            out.append(dict(title=j["title"], location=j.get("location", ""), url=j.get("jobUrl", ""),
                            posted=(j.get("publishedAt") or "")[:10], team=j.get("department", ""),
                            remote=bool(j.get("isRemote"))))
    elif kind == "lever":
        for j in get(f"https://api.lever.co/v0/postings/{slug}?mode=json"):
            c = j.get("categories", {})
            out.append(dict(title=j["text"], location=c.get("location", ""), url=j["hostedUrl"], team=c.get("team", ""),
                            posted=datetime.date.fromtimestamp(j.get("createdAt", 0) / 1000).isoformat() if j.get("createdAt") else ""))
    return out


def detail(url):
    """Plain-text description for a Greenhouse / Ashby / Lever job URL."""
    m = re.search(r"greenhouse\.io/(?:embed/job_app\?for=)?([\w-]+)/jobs/(\d+)", url) or re.search(r"job-boards\.greenhouse\.io/([\w-]+)/jobs/(\d+)", url)
    if m:
        return text(get(f"https://boards-api.greenhouse.io/v1/boards/{m[1]}/jobs/{m[2]}").get("content", ""))
    m = re.search(r"jobs\.ashbyhq\.com/([\w.-]+)/([\w-]+)", url)
    if m:
        for j in get(f"https://api.ashbyhq.com/posting-api/job-board/{m[1]}?includeCompensation=true").get("jobs", []):
            if m[2] in j.get("jobUrl", ""):
                pay = (j.get("compensation") or {}).get("compensationTierSummary") or ""
                return text(j.get("descriptionHtml", "")) + ("\n\nCompensation: " + pay if pay else "")
        return "Job not found on the board (it may have closed)."
    m = re.search(r"jobs\.lever\.co/([\w-]+)/([\w-]+)", url)
    if m:
        j = get(f"https://api.lever.co/v0/postings/{m[1]}/{m[2]}")
        return j.get("descriptionPlain", "") + "\n\n" + "\n".join(l.get("text", "") + ":\n" + text(l.get("content", "")) for l in j.get("lists", []))
    return "Unsupported URL: open it in a browser."


def targets():
    """targets.md lines like: - Anthropic | greenhouse | anthropic"""
    rows = []
    for line in open(os.path.join(ROOT, "targets.md"), encoding="utf-8"):
        p = [x.strip() for x in line.strip().lstrip("-*").split("|")]
        if len(p) == 3 and p[1].lower() in ("greenhouse", "ashby", "lever"):
            rows.append((p[0], p[1].lower(), p[2]))
    return rows


def prefs():
    """Read 'Key: value' lines from preferences.md."""
    d = {}
    for line in open(os.path.join(ROOT, "preferences.md"), encoding="utf-8"):
        m = re.match(r"\s*[-*]?\s*([A-Za-z ]+):\s*(.+)", line)
        if m:
            d[m[1].strip().lower()] = m[2].strip()
    return d


def words(v):
    return [w.strip().lower() for w in re.split(r"[,;]", v or "") if w.strip() and w.strip().lower() != "not specified"]


def main():
    if "--detail" in sys.argv:
        print(detail(sys.argv[sys.argv.index("--detail") + 1])); return
    p = prefs()
    want, avoid, places = words(p.get("title keywords")), words(p.get("avoid keywords")), words(p.get("locations"))
    run = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
    out_dir = os.path.join(ROOT, "results", run); os.makedirs(out_dir, exist_ok=True)
    keep, log = [], []
    for company, kind, slug in targets():
        try:
            jobs = board(kind, slug)
        except Exception as e:
            log.append(f"{company}: blocked or unavailable ({str(e)[:60]})"); continue
        hit = 0
        for j in jobs:
            t, loc = j["title"].lower(), (j.get("location") or "").lower()
            if want and not any(w in t for w in want): continue
            if any(w in t for w in avoid): continue
            remote = j.get("remote") or "remote" in loc
            if places and not remote and not any(w in loc for w in places): continue
            j.update(company=company, source=kind, remote=bool(remote)); keep.append(j); hit += 1
        log.append(f"{company}: {len(jobs)} open roles, {hit} match your keywords")
    json.dump({"run_id": run, "preferences": p, "log": log, "jobs": keep}, open(os.path.join(out_dir, "candidates.json"), "w", encoding="utf-8"), indent=1)
    with open(os.path.join(out_dir, "candidates.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["company", "title", "location", "remote", "team", "posted", "url", "source"], extrasaction="ignore"); w.writeheader(); w.writerows(keep)
    print("\n".join(log)); print(f"\n{len(keep)} candidate roles -> results/{run}/candidates.json")


if __name__ == "__main__":
    main()
