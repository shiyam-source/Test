#!/usr/bin/env python3
"""Writes x-playbook/POSTS.md (all 70 posts, copy-paste ready, with the files to attach) and build/posts.json
(the same data for the HTML playbook)."""
import glob, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "content"))
import config as C  # noqa: E402
import f1_docs, f2_swipes, f3_threads, f45_text, f6_docs, f7_threads  # noqa: E402


def files(fmt, slug, suffix=""):
    """Rendered files for one post: <slug><suffix>.png|jpg, or numbered pages <slug><suffix>-N.png in page order."""
    import re
    rx = re.compile(re.escape(slug + suffix) + r"(-(\d+))?\.(png|jpg)$")
    found = [(int(m.group(2) or 0), f) for f in os.listdir(os.path.join(ROOT, "assets", fmt)) if (m := rx.match(f))]
    return [os.path.join("assets", fmt, f) for _, f in sorted(found)]


def title_of(t):
    return " ".join(x.strip() for x in t if x.strip()) if isinstance(t, (tuple, list)) else t


FORMATS = [
    dict(id="F1", name="The 2-4 page doc", origin="@irabukht", kind="Short post + 2 to 4 page document as images",
         how="Post the line, attach the pages as images in order (X shows up to 4). Documents get copied into Slack and DMs, and copy-link is weighted 28x a like in X's ranking code."),
    dict(id="F2", name="The swipe file", origin="@ryangrowthh", kind="Short post + one dense swipe-file image",
         how="One image people screenshot and save. Bookmarks aren't in X's ranking formula today, but DM shares (weighted 7.1x a like) and copy-link (28x) are, and a swipe file gets both."),
    dict(id="F3", name="The countdown thread", origin="@ryangrowthh", kind="Thread: hook + hero image, tip + follow line, items counted down, bonus image",
         how="Tweet 1 carries the hero image. Each numbered tweet gets a screenshot you capture yourself (the shot list says what). Bonus image closes the thread."),
    dict(id="F4", name="The two-beat line", origin="@bencera", kind="Text only, one to three lines",
         how="No image. Post it between bigger posts. These earn replies: a reply is weighted 7.1x a like, and 28x when it comes from a mutual follow on your original post."),
    dict(id="F5", name="If I had to start over", origin="@bencera", kind="Text only, long numbered list",
         how="No image, no thread. One long post (Premium). Put the strongest point at 1 and the most surprising at 4 or 5, where people decide to keep reading."),
    dict(id="F6", name="The two-page case study", origin="@spreadjam", kind="Short post + 2-page clean doc",
         how="Attach both pages. One company or person, what they did, what happened, sourced on the page."),
    dict(id="F7", name="The annotated breakdown", origin="@spreadjam", kind="Long post with /1 /2 sections + one annotated screenshot",
         how="Real screenshot of the source with a red box and arrows. The post ends with a reply-keyword CTA. Each one is tied to a real asset in this playbook, and an ungated line is included if you'd rather not gate."),
]


def build():
    posts = []
    for d in f1_docs.DOCS:
        posts.append(dict(fmt="F1", slug=d["slug"], title=title_of(d["title"]), tweets=[dict(text=d["post"], attach=files("f1", d["slug"]))]))
    for d in f2_swipes.SWIPES:
        posts.append(dict(fmt="F2", slug=d["slug"], title=d["title"], tweets=[dict(text=d["post"], attach=files("f2", d["slug"]))]))
    for t in f3_threads.THREADS:
        n = len(t["items"])
        tw = [dict(text=t["hook"], attach=files("f3", t["slug"], "-hero"), note="Tweet 1"),
              dict(text=t["tip"], attach=[], note="Tweet 2")]
        for i, (head, body, shot) in enumerate(t["items"]):
            tw.append(dict(text=f"{n - i}. {head}\n\n{body}", attach=[], shot=shot, note=f"Tweet {i + 3}"))
        tw.append(dict(text=t["bonus"][0], attach=files("f3", t["slug"], "-bonus"), note=f"Tweet {n + 3}"))
        first = t["hook"].split("\n")[0]
        posts.append(dict(fmt="F3", slug=t["slug"], title=first, tweets=tw))
    for i, line in enumerate(f45_text.F4, 1):
        posts.append(dict(fmt="F4", slug=f"f4-{i:02d}", title=line.split("\n")[0], tweets=[dict(text=line, attach=[])]))
    for d in f45_text.F5:
        posts.append(dict(fmt="F5", slug=d["slug"], title=d["post"].split("\n")[0], tweets=[dict(text=d["post"], attach=[])]))
    for d in f6_docs.DOCS:
        posts.append(dict(fmt="F6", slug=d["slug"], title=title_of(d["title"]), tweets=[dict(text=d["post"], attach=files("f6", d["slug"]))]))
    for d in f7_threads.POSTS:
        kw = d["post"].rstrip().rsplit('"', 2)[-2] if d["post"].rstrip().endswith('"') else ""
        posts.append(dict(fmt="F7", slug=d["slug"], title=d["post"].split("\n")[0],
                          tweets=[dict(text=d["post"], attach=files("f7", d["slug"]))],
                          source=d["shot"]["url"], keyword=kw, cta_asset=d["cta_asset"], cta_open=d["cta_open"]))
    return posts


# ---------------------------------------------------------------- calendar
# Mon 7 Dec to Thu 31 Dec 2026, 3 posts a day (2 on 24 and 26 Dec, none on 25 Dec) = 70 slots.
# Slot A = the big post of the day (thread or breakdown), B = a document, C = a swipe file, list or one-liner.
# Time-sensitive posts go first: news from 3-4 Dec, "before 31 December", the last-two-weeks data roundup.
BIG = ["f7-05-salesforce-cyber-week", "f3-01-bot-team", "f7-09-search-console", "f3-08-12-numbers", "f7-03-openai-1b",
       "f3-05-agents-on-your-site", "f7-08-moonshot", "f3-04-chatgpt-ads-2026", "f7-01-google-docs", "f3-09-x-growth-lessons",
       "f7-02-stream", "f3-06-bot-prompts", "f7-04-meta-muse", "f3-02-agents-2027", "f7-06-rankscope",
       "f3-07-experiments", "f7-07-loop-earplugs", "f3-03-reading-list", "f7-10-x-algorithm", "f3-10-agent-pages"]
DOC = ["f1-03-x-2027", "f6-06-tony-chan", "f1-01-chatgpt-ads", "f6-01-hubspot", "f1-10-2027-budget", "f6-09-eric-siu",
       "f1-02-google-ai-mode", "f6-04-mintlify", "f1-04-agent-readable-site", "f6-02-jotform", "f1-08-measure-ai-search",
       "f6-07-miguel", "f1-05-sell-to-agents", "f6-05-evil-martians", "f1-06-b2b-deals-2027", "f6-08-duck-says",
       "f1-07-every-engine", "f6-03-merge", "f1-09-agent-team", "f6-10-slate-citation-lab"]
MED = ["f2-06-before-dec-31", "f5-01-x-from-zero", "f2-01-b2b-hooks", "f5-03-cmo-flat-budget", "f2-03-reply-openers",
       "f5-02-first-100-customers", "f2-04-grok-bot-jobs", "f5-06-90-days-chatgpt", "f2-02-buyer-prompts", "f5-09-chatgpt-ads-5k",
       "f2-07-chatgpt-ad-copy", "f5-04-website-for-agents", "f2-05-page-templates", "f5-07-first-marketer",
       "f2-08-ai-visibility-tool-questions", "f5-08-junior-marketer", "f2-09-2027-metrics", "f5-05-agency-2027",
       "f2-10-linkedin-to-x", "f5-10-one-person-team"]
LIGHT = ["f4-03", "f4-01", "f4-02", "f4-06", "f4-04", "f4-09", "f4-05", "f4-07", "f4-08", "f4-10"]


def calendar():
    import datetime as dt
    days = [dt.date(2026, 12, 7) + dt.timedelta(d) for d in range(25)]
    days = [d for d in days if d != dt.date(2026, 12, 25)]  # 24 days
    big, doc, med, light = list(BIG), list(DOC), list(MED), list(LIGHT)
    out, c_turn = [], 0
    for i, d in enumerate(days, 1):
        a = doc.pop(0) if i in (6, 12, 18, 24) else big.pop(0)
        b = med.pop(0) if i % 3 == 0 else doc.pop(0)
        row = [a, b]
        if d not in (dt.date(2026, 12, 24), dt.date(2026, 12, 26)):
            # alternate list/swipe and one-liner, starting with the one-liner on day 1
            pick_light = (c_turn % 2 == 0 and light) or not med
            row.append(light.pop(0) if pick_light else med.pop(0))
            c_turn += 1
        out.append(dict(date=d.isoformat(), day=d.strftime("%a %-d %b"), slots=row,
                        note=("Your weekly Article goes out" if d.weekday() == 2 else
                              "Quote yesterday's Article" if d.weekday() == 3 else "")))
    left = big + doc + med + light
    assert not left, left
    return out


def md(posts, cal=None):
    out = [f"# 70 X posts for {C.NAME} ({C.HANDLE})", "",
           "Seven formats, ten posts each. Every post is ready to paste. Files to attach are listed above each post, "
           "in upload order. Every number traces to SOURCES.md or the source line on the asset. Edit names and handles in content/config.py and re-run build/render_all.sh.", "",
           "Rules used throughout: nothing older than about six weeks unless it's the baseline for a 2027 call, vendor numbers are labelled as vendor-reported, "
           "and no reply or DM is automated.", ""]
    if cal:
        ids = {p["slug"]: f"{p['fmt']}-{[q for q in posts if q['fmt'] == p['fmt']].index(p) + 1:02d}" for p in posts}
        out += ["## Posting calendar, 7 to 31 December 2026", "",
                "Three posts a day. A = the big post (thread or breakdown), B = a document, C = a swipe file, list or one-liner. "
                "Put the post you can stay online for in the slot where you can reply for the first hour.", "",
                "| Day | A | B | C | Also |", "|---|---|---|---|---|"]
        for c in cal:
            sl = [ids[x] for x in c["slots"]] + [""] * (3 - len(c["slots"]))
            out.append(f"| {c['day']} | {sl[0]} | {sl[1]} | {sl[2]} | {c['note']} |")
        out.append("")
    for f in FORMATS:
        out += [f"## {f['id']} · {f['name']}", "", f"Format from {f['origin']}. {f['kind']}.", "", f["how"], ""]
        for k, p in enumerate([p for p in posts if p["fmt"] == f["id"]], 1):
            out += [f"### {f['id']}-{k:02d} · {p['title']}", ""]
            if p["fmt"] == "F7":
                out += [f"Source in the screenshot: {p['source']}", ""]
            for t in p["tweets"]:
                if t.get("note"):
                    out.append(f"**{t['note']}**" + (f" · screenshot to capture: {t['shot']}" if t.get("shot") else ""))
                if t["attach"]:
                    out.append("Attach: " + ", ".join(f"`{a}`" for a in t["attach"]))
                out += ["", "```text", t["text"], "```", ""]
            if p["fmt"] == "F7":
                out += [f"When someone replies \"{p['keyword']}\": send them the {p['cta_asset']} from this playbook.", "",
                        f"Rather not gate it? Swap the last two lines for: \"{p['cta_open']}\" and post the asset as the first reply.", ""]
    return "\n".join(out)


if __name__ == "__main__":
    posts = build()
    assert len(posts) == 70, len(posts)
    cal = calendar()
    slots = {sl: (c["date"], "ABC"[k]) for c in cal for k, sl in enumerate(c["slots"])}
    assert set(slots) == {p["slug"] for p in posts}, set(slots) ^ {p["slug"] for p in posts}
    open(os.path.join(ROOT, "POSTS.md"), "w").write(md(posts, cal))
    json.dump(dict(formats=FORMATS, posts=posts, calendar=cal), open(os.path.join(ROOT, "build", "posts.json"), "w"), indent=1, ensure_ascii=False)
    print("70 posts ->", os.path.join(ROOT, "POSTS.md"))
