#!/usr/bin/env python3
"""Free keyword research from search-engine autocomplete.

    python3 _blog/keywords.py canada              # every Canada seed, best phrases first
    python3 _blog/keywords.py walkfirst
    python3 _blog/keywords.py --brief "citizenship oath" --gl ca
                                                  # keyword brief for one post

Sources (no account, no API key):
  - Google autocomplete  (suggestqueries.google.com)
  - DuckDuckGo autocomplete (duckduckgo.com/ac), a second, independent engine

For each seed it asks both engines for completions of the seed, the seed +
each letter a-z, and question forms ("how <seed>", "can <seed>", ...).

Scoring: a phrase earns points every time it is suggested, more for a
higher position, and a bonus when BOTH engines suggest it. Phrases suggested
for many prompts, near the top, by both engines, are the ones people type
most. Autocomplete has no search volumes: it tells you the words people use
and which variants are common, not how many people. Search Console and Bing
Webmaster Tools give real numbers once pages are live.

--brief prints what a writer needs for one post: a primary keyword (for the
title, H1, slug, first sentence, meta description), secondary keywords (for
H2s and body), and the question phrasings (for H2s and FAQ).
"""
import json
import re
import string
import sys
import time
import urllib.parse
import urllib.request
from collections import defaultdict

SEEDS = {
    "canada": ("ca", [
        "canadian citizenship test", "citizenship test canada", "discover canada",
        "canadian citizenship", "citizenship ceremony canada", "citizenship oath canada",
        "citizenship interview canada", "citizenship hearing canada",
        "canadian citizenship application", "after canadian citizenship",
    ]),
    "walkfirst": ("us", [
        "walking", "walking after eating", "steps a day", "walking for weight loss",
        "screen time", "phone addiction", "stop scrolling", "app blocker",
    ]),
    "rockiva": ("us", [
        "how to identify rocks", "how to tell if a rock is", "how to identify crystals",
        "how to identify gemstones", "geode", "meteorite", "rock identifier", "mohs hardness",
        "quartz vs", "rockhounding",
    ]),
}
QUESTIONS = ["how", "what", "when", "can", "is", "do", "why", "does", "which", "where"]
NOISE = re.compile(r"walking dead|walking pneumonia|walking cane|walking boot|meme|lyrics|movie|"
                   r"zendaya|issa rae|jesus|excel|tours|discover card|credit card|cast\b|plank|plantar|"
                   r"\bplant|onion|planet|spam|ad ?block|gif\b|cartoon|images\b|insurance|uk\b", re.I)
UA = {"User-Agent": "Mozilla/5.0 (compatible; keyword-research)"}


def fetch_json(url):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=15) as r:
                return json.loads(r.read().decode("utf-8", "replace"))
        except Exception:
            time.sleep(1 + attempt)
    return None


def google(q, gl):
    d = fetch_json("https://suggestqueries.google.com/complete/search?" +
                   urllib.parse.urlencode({"client": "firefox", "hl": "en", "gl": gl, "q": q}))
    return d[1] if d else []


def duckduckgo(q, gl):
    d = fetch_json("https://duckduckgo.com/ac/?" + urllib.parse.urlencode({"q": q, "kl": f"{gl}-en"}))
    return [x["phrase"] for x in d] if d else []


def collect(seeds, gl):
    score, hits, engines = defaultdict(int), defaultdict(int), defaultdict(set)
    for seed in seeds:
        prompts = [seed] + [f"{seed} {c}" for c in string.ascii_lowercase] + [f"{w} {seed}" for w in QUESTIONS]
        for p in prompts:
            for name, fn in (("g", google), ("d", duckduckgo)):
                for rank, phrase in enumerate(fn(p, gl)):
                    phrase = phrase.lower().strip()
                    if NOISE.search(phrase):
                        continue
                    score[phrase] += 10 - min(rank, 9)
                    hits[phrase] += 1
                    engines[phrase].add(name)
            time.sleep(0.12)
    total = {k: score[k] * (1.5 if len(engines[k]) == 2 else 1) for k in score}
    return total, hits, engines


def is_question(p):
    return bool(re.match(r"^(how|what|when|can|is|do|does|why|which|where|who|are|should|will)\b", p))


def main():
    a = sys.argv[1:]
    if "--brief" in a:
        topic = a[a.index("--brief") + 1]
        gl = a[a.index("--gl") + 1] if "--gl" in a else "us"
        total, hits, eng = collect([topic], gl)
        ranked = sorted(total, key=lambda k: -total[k])
        words = set(topic.lower().split())
        # Two-word topics need both words; longer ones may drop one (e.g. "after" vs "over").
        need = len(words) if len(words) <= 2 else len(words) - 1
        on_topic = [k for k in ranked if len(words & set(k.split())) >= need]
        statements = [k for k in on_topic if not is_question(k)]
        questions = [k for k in on_topic if is_question(k)]
        print(f"# Keyword brief: {topic} ({gl.upper()})\n")
        print("Primary keyword (title, H1, slug, first sentence, meta description):")
        for k in statements[:3]:
            print(f"  {k}  [score {total[k]:.0f}, engines {''.join(sorted(eng[k]))}]")
        print("\nSecondary keywords (H2s and body, worded naturally):")
        for k in statements[3:15]:
            print(f"  {k}")
        print("\nQuestions people ask (H2s and FAQ, answer each in 1-2 sentences):")
        for k in questions[:12]:
            print(f"  {k}")
        print("\nUse judgment: drop phrases that are off-topic, about another country, or that the "
              "post can't answer from its sources.")
        return
    gl, seeds = SEEDS[a[0]]
    total, hits, eng = collect(seeds, gl)
    for k in sorted(total, key=lambda k: (-total[k], k)):
        print(f"{total[k]:.0f}\t{hits[k]}\t{''.join(sorted(eng[k]))}\t{k}")


if __name__ == "__main__":
    main()
