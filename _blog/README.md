# Per-app blogs

Three app blogs are built from this folder. GitHub Pages does not publish it,
because the name starts with an underscore.

| App | Blog page | Post sources |
|---|---|---|
| Canadian Citizenship - 2027 | `/apps/canada-citizenship/en/blog/` | `_blog/posts/canada/` |
| WalkFirst | `/apps/walkfirst/blog/` | `_blog/posts/walkfirst/` |
| Rockiva | `/apps/rockiva/blog/` | `_blog/posts/rockiva/` |

WalkFirst's older posts stay at `/blog/<slug>/` (their URLs rank; don't move
them). The WalkFirst blog page lists them alongside the new ones.

## Add a post

1. Pick the topic and run its keyword brief:
   `python3 _blog/keywords.py --brief "<primary keyword>" --gl ca` (or `us`).
   Follow the placement rules in `_blog/keywords.md`.
2. Write `_blog/posts/<app>/<slug>.html`. Front matter and format are
   described at the top of `build.py`; copy an existing post. `category`
   is required.
3. `node _blog/covers.js` makes a plain 1200x630 words-only card for any post
   without a cover. It stands in until the photo is ready (see Covers below).
4. `python3 _blog/build.py` regenerates the post pages, the blog page, the
   RSS feed, the sitemap entries, `llms.txt` and the "From the blog" block
   on the landing page. Use it to preview: `python3 -m http.server 8000`.
5. **Commit only the sources:** the post file and its cover. Discard the
   generated changes (`git checkout -- apps sitemap.xml llms.txt`). After a
   merge, `.github/workflows/blog-build.yml` rebuilds and commits the
   generated pages on main and pings IndexNow. That way drafts never
   conflict with each other and can be merged in any order.
6. Open a pull request. **Merging it publishes the post.** Nothing goes live
   without Jobin's approval.

Never edit the generated `index.html` / `feed.xml` files under the blog
folders by hand; edit the source and rebuild.

## Rules for every post

- **Answer first.** The `post-tldr` "In short" box answers the title's
  question in 2 to 3 sentences. Search engines and AI answers quote it.
- **Title like a search.** The primary keyword from the brief, exactly as
  people type it, goes in the slug, `seo_title` (60 characters or fewer,
  keyword first), the `title` (H1), the first sentence of "In short" and
  the `description` (about 140 to 155 characters). Secondary keywords and
  questions go in H2s and FAQs. Full rules: `_blog/keywords.md`.
- **800 to 1,200 words**, question-style `<h2>`s, a "Sources" list and 3 to 5
  FAQs at the end.
- **Every fact links to its source.** Canada: canada.ca (IRCC, Discover
  Canada) only. WalkFirst: CDC, WHO, peer-reviewed studies (PubMed), and for
  iPhone features (Screen Time, its limits, Downtime, Focus) Apple's own
  pages on support.apple.com, using the current iOS names and menu paths.
  Rockiva: geological surveys, the National Park Service, universities and
  museums, never rock-shop or hobby blogs.
  No invented statistics. If a fact can't be verified, leave it out.
- **If a topic can't be sourced, take the next one.** Don't stop the run:
  draft the next topic in `topics.md` and say in the pull request which
  topic was skipped and why.
- **Never imply the app or blog is official.** The Canada app is independent
  of the Government of Canada and IRCC.
- **Health posts are general information, not medical advice.** Say when to
  check with a doctor.
- **Link internally:** 2+ links to related posts, plus the `<!-- cta -->`
  marker for the mid-article app box. The end box and the App Store badge
  are added by the builder.
- **Rockiva is a first opinion.** Never say a photo proves what a rock is or
  what it's worth. Point to a gemologist or geologist for valuable finds.
- **No mascots on covers**, for any app. See Covers.
- Plain, friendly English; Canadian spelling on the Canada blog ("practise"
  as a verb, "licence").

## Covers

Every post gets a realistic photo of its topic. No mascot, cartoon, app icon,
logo or text in the picture, and no government emblem, flag-bearing document
or real person's likeness that could look official.

1. The writer puts one ready-to-paste ChatGPT image prompt in the pull
   request description, under "Cover image needed before merging".
2. Jobin makes the image in ChatGPT and sends it back.
3. Check it (right topic, nothing misspelled or misleading), crop it to
   1200x630, save it as `images/blog/<app>-<slug>.png` over the words-only
   card, and add a `cover_alt:` line that describes the photo. For a stock
   photo, credit the photographer in the post too.

## Schedule

Three posts a week per app, each drafted by a scheduled Claude session as a
pull request for approval:

- Canada: Monday, Wednesday, Friday
- WalkFirst: Tuesday, Thursday, Saturday

Topics come from `_blog/topics.md`, ordered by search demand and
winnability (method and data in `_blog/keywords.md`; refresh with
`python3 _blog/keywords.py <app>`). The writer takes the first topic whose
slug has no post and no open pull request, and doesn't edit `topics.md`.

## Categories and pillar pages

Every post has a `category:` from the app's list in `build.py`; the blog
page shows a filter chip per category. Canada's test guide and practice
test are pillar pages: posts go deep on one question and link to them,
and never repeat their whole subject.

## Launch day (Canada)

The blog copies the landing page's `is-prelaunch` / `is-live` state. After
the launch switch in `apps/canada-citizenship/LAUNCH.md`, run
`python3 _blog/build.py` so the blog's App Store buttons switch too.
