# Keyword research and SEO/AEO rules

Last full run: 30 Nov 2026. Canada: about 2,000 phrases (Google gl=ca +
DuckDuckGo). WalkFirst: about 3,000 phrases (gl=us + DuckDuckGo). Raw output
isn't committed; rerun `python3 _blog/keywords.py canada|walkfirst`.

## Free tools, and what each is for

| Tool | Free? | What it tells us | Used |
|---|---|---|---|
| Google autocomplete (`keywords.py`) | Yes | The exact words people type, and which variants are common | Every run |
| DuckDuckGo autocomplete (`keywords.py`) | Yes | A second engine; a phrase suggested by both is stronger | Every run |
| Results-page check (web search) | Yes | Who ranks now: government, big brands, small blogs, forums. Decides whether a keyword is winnable | Per topic |
| Google Search Console | Yes, needs the site verified | Real impressions, clicks and positions for our pages | After launch (Jobin sets up once) |
| Bing Webmaster Tools | Yes, needs the site verified | Real Bing data and a keyword tool with volumes. Bing feeds ChatGPT search and Copilot | After launch (Jobin sets up once) |
| Google Keyword Planner | Yes with a Google Ads account (no spend) | Monthly search volume ranges | Optional, Jobin's account |
| Google Trends | Yes | Relative interest over time | Blocks cloud servers; check by hand if needed |

Autocomplete gives wording, not volume. Search Console gives volume and
position once pages are live, and it decides what we rewrite.

## How a topic is chosen

1. **Demand.** Phrases that both engines suggest, for many prompts, near
   the top. Cluster by intent; one post per intent.
2. **Winnability.** Look at the top results. If the page is all
   government sites and national health brands, go for a narrower phrase.
   If small sites and forums rank (CitizenPass, CanadaVisa forum, vendor
   blogs), a focused, sourced post can win.
3. **App fit.** Prefer topics where the app is a natural next step
   (test prep, audio study, app blockers), but cover the whole journey
   (interview, ceremony, oath) because that traffic links to the app too.
4. **No cannibalisation.** One page per intent. Canada's
   `/en/test-guide/` and `/en/practice-test/` own "how the test works" and
   "practice test"; posts link to them instead of repeating them.

## Where keywords go in a post (SEO)

- **Primary keyword**, exactly as people type it, in: the slug, `seo_title`
  (60 characters or fewer, keyword first), the H1 `title`, the first
  sentence of the "In short" box, and the meta `description`.
- **Secondary keywords** in the H2s and body, written naturally. Never
  stuff; a phrase that reads badly gets reworded.
- **Questions** from the brief become question-style H2s or FAQ entries,
  each answered in the first one or two sentences under it.
- **Internal links**: 2+ to related posts, 1 to the pillar page, anchor
  text using the target page's primary keyword.
- **Freshness**: when a post changes, set `updated:`; the builder writes
  `dateModified` and the sitemap date.

## Answer engines (AEO: ChatGPT, Perplexity, Google AI Overviews, Copilot)

- **Answer first.** The "In short" box answers the title's question in 2
  to 3 plain sentences that can be quoted on their own.
- **Self-contained sections.** Each H2 answers one question, with the fact
  and its official source in the same paragraph.
- **Cite official sources inline** (canada.ca, CDC, WHO, studies). AI
  answers favour pages that cite authorities.
- **Structured data**: BlogPosting, FAQPage and BreadcrumbList on every
  post (the builder adds them).
- **Get crawled fast.** IndexNow pings Bing on every publish
  (`.github/workflows/blog-build.yml`). `llms.txt` lists every page with a
  one-line summary. `robots.txt` allows all crawlers, including GPTBot,
  ClaudeBot and PerplexityBot.
- **Be the accurate one.** Several ranking pages still say the test is
  30 minutes or name the Queen. Dated, sourced facts are our edge.

## What the data says (30 Nov 2026)

### Canada: biggest clusters

| Cluster | Top phrases (both engines unless noted) | Results page | Plan |
|---|---|---|---|
| Interview | canadian citizenship interview questions (top phrase overall); interview with officer | IRCC + CitizenPass + CIC News | Topic 1 |
| After the ceremony | after canadian citizenship ceremony; passport after ceremony | IRCC, CitizenPass, CIC News, lawyers (medium) | Topic 2 |
| Oath | oath of citizenship canada (pdf, text, english and french) | IRCC, Wikipedia, laws site | Topic 3 |
| Audio | canadian citizenship test audio; discover canada audio | IRCC audio page + Audible listings only (winnable) | Topic 4, strong app fit |
| Over 55 | canadian citizenship requirements over 55; after age 55 | IRCC + immigration lawyers | Topic 5 |
| Ceremony | in person citizenship ceremony canada; ceremony dates; online ceremony | IRCC + CitizenPass | Published |
| Discover Canada | discover canada study guide (pdf, audio, 2026) | IRCC + PDF mirrors | Published (retitled) |
| Practice / questions | canadian citizenship test practice (2026); questions | CitizenPass, citizentest.ca, CIC News | Pillar: /en/practice-test/ |
| Hard / fail | is the canadian citizenship test hard; what happens if you fail | Mixed; low volume | Published (fail); topic 7 |

Main competitor: **citizenpass.ca** ranks for most of these with one post
per exact phrase (slug = phrase). Our edge: correct 2026 facts, every claim
sourced, French, and the app.

### WalkFirst: biggest clusters

| Cluster | Top phrases | Results page | Plan |
|---|---|---|---|
| Walking for weight loss | walking for weight loss (plan, calculator, how much) | Very hard: Cleveland Clinic, WW, AARP | Topic 3, narrow angle |
| Walking after eating | walking after eating benefits / blood sugar / weight loss | Hard: Cleveland Clinic, UCLA, Healthline | Published; topic 7 adds weight loss |
| Steps a day | steps a day to lose weight; by age; calculator | Hard | Topics 4, 6 |
| Phone addiction | phone addiction symptoms / help / in teens | Medium: Hopkins + many small sites | Topic 5 |
| App blockers | do app blockers work; app blocker iphone; free | "do app blockers work": vendor blogs (winnable); "app blocker iphone": App Store, Norton, Aura (medium) | Topics 1, 2: closest to a download |
| Screen time | screen time before bed; do screen time limits work | Medium | Topic 8 |
| Exercise | is walking good exercise (5x "does walking count as exercise") | Hard: MD Anderson, Time | Published (retitled) |
