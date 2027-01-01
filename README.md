# sites

[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/attentionmatters-dev/sites/badge)](https://scorecard.dev/viewer/?uri=github.com/attentionmatters-dev/sites)

Landing pages of the Attention Matters brand family, built with [Hugo](https://gohugo.io/) and served from one small container image on [fruehlux](https://github.com/attentionmatters-dev/fruehlux) (ADR-0020 there).

| Address | Source | State |
| --- | --- | --- |
| attentionmatters.dev | `sites/attentionmatters.dev/` | Live; homepage and journal, also hosts the legal texts for all domains |
| attentionmatters.dev/fruehlux/ | `sites/attentionmatters.dev/content/de/fruehlux.md` | Project page |
| attentionmatters.dev/klarflux/ | `sites/attentionmatters.dev/content/de/klarflux.md` | Project page |
| attentionmatters.dev/halokline/ | `sites/attentionmatters.dev/content/de/halokline.md` | Project page |
| attentionmatters.dev/wuffchat/ | `sites/attentionmatters.dev/content/de/wuffchat.md` | Project page with a link to the chat on app.wuffchat.de |

The site is German and English (ADR-0026 in fruehlux), under `/de/` and `/en/`; the table leaves the prefix out. The project pages live under their own path on attentionmatters.dev (ADR-0024 in fruehlux). The project domains fruehlux.de, klarflux.de, halokline.de and wuffchat.de redirect there permanently; fruehlux answers those redirects, this image does not serve them.

## Languages

German is the source: pages and journal posts are written in `content/de/`. The English pages in `content/en/` are written by `tools/translate.py` with the OpenAI API: the workflow *Translate* runs once a pull request is ready (not a draft) and commits the English pages of changed German pages to the pull request; drafts are not translated. A ready pull request whose English pages are missing or outdated fails *Checks*. Each English page records a fingerprint of its German source (`sourceHash`) and, if made by the tool, `machineTranslated: true`, which the footer shows as a note. The English page keeps its own `slug` and `seoTitle`. A hand correction of an English page stays until the German source changes. The legal texts carry `translate: false`; their English versions are kept by hand from the brand repository. Template strings are in `themes/attention-matters/i18n/`.

nginx sends a path without a language prefix (`/`, `/fruehlux/`, old links) to `/de/…` if German is the browser's first language, otherwise to `/en/…` (302, no script, no cookie). A request that names no language, as search engines do, goes permanently to `/de/…` (301, ADR-0039 in fruehlux). The header links to the same page in the other language.

The workflow needs the repository secrets `OPENAI_API_KEY` and `BOT_PRIVATE_KEY` and the variable `BOT_CLIENT_ID`. The last two belong to the GitHub App `am-sites-bot`, installed on this repository only (contents and pull requests: write), which issues a token per run.

A project page is a content file with `layout: "project-page"` and the front matter `mark`, `project`, `outcome`, `repo`, `story` and, optionally, `cta`, `architecture` and `performance`. It has four tabs on one page, switched by CSS `:target` without a script: *Überblick* (story, worked example, side card with stack and repository), *Leistung* (`#performance`), *Architektur* (`#architecture`) and *Journal* (all posts of the project). Without an anchor the overview shows.

- **Leistung** shows the project's status and figures from `data/outcome.json` (see *Outcome figures*; the figures of a project are laid out in `partials/figures/<mark>.html`), each with its target and the norm behind it, and its hypotheses (`performance.hypotheses`: `state` as `confirmed`, `on_track` or `refuted`, `text`, optional `note`; until then a placeholder), plus an optional `performance.source` line and `performance.note` for a project without figures.
- **Architektur** shows up to four facts, leaving out those without a value (`architecture.facts`: `type`, `runtime`, `tech`, `model`), the picture of the application (see *Architecture pictures*), optionally a proof in words (`architecture.proof`) and at most three decisions and three security points (`architecture.decisions`, `architecture.security`: `label`, optional `adr` and `url`). Only what the project's public repository already states goes here; no hosts, ports or configuration. A project without them shows `architecture.note`.

The project tiles on the home page and on the projects page show the status from `data/outcome.json` (`preparing = true` in `params.projects` shows "In Arbeit"); the whole tile links to the project page.

## Writing

Page texts and journal posts follow the owner's tone-of-voice guide, which is kept privately: one moment per post with a takeaway for the reader, at most 500 words, titles without technical terms, and a separate check step after writing. The owner merges every change to a text. Posts that touch a red flag (security details, private infrastructure, internal figures and others listed in [`CLAUDE.md`](CLAUDE.md)) need the owner's attention in particular: the CI step *Red flags* matches newly written German lines against terms from the secret `SITES_RED_FLAGS` (locally the git-ignored file `.redflags`) and fails until the owner sets the label `red-flag-ok`. The label `owner-review` holds a pull request in the same way when no term matches.

The glossary (`content/de/glossar/`, footer link, English `/en/glossary/`) explains one term per page by the same guide, as schema.org `DefinedTerm` in microdata. Its front matter lists the spellings under `match`; `tools/link_glossary.py` links the first use of each term in every German post and entry with the shortcode `{{< g "key" >}}…{{< /g >}}`, which shows the definition on hover and leads to the entry. *Checks* fails when a term is used without its link. Linking does not change the text, so a current English page gets the link too (spellings under `matchEn`) and is not translated again. Each entry lists the posts that link to it.

### How a text is made

Journal posts and glossary entries are generated once and then frozen, like a container image: the result is stored in Git, and the website build uses no language model.

1. **Recipe:** the owner's editorial session, with a recipe kept outside this repository, does the steps: collect facts from the public repositories fruehlux, klarflux, dogbot and halokline (this repository may support a story, never start one), choose the moment, write by the guide, review with a fresh context, link the glossary. The owner starts every text and releases it with the merge.
2. **Inventory:** [`editorial/inventory.toml`](editorial/inventory.toml) records for every text its sources, the reader's question, the review and a fingerprint of the reviewed text. It lies outside `content/`, so that a change there does not trigger a new translation.
3. **Check:** `tools/check_editorial.py` (part of `tools/check.sh`) fails when a text has no entry, an address, date or project changed, a source is not public, a text has more than 500 words, or a reviewed text was changed without a new review. Texts from recipe 2 on also need a search title (`seoTitle`), a description of 70 to 160 characters and a link that leads on. `--open` lists the texts still to do.

A failed run leaves the published text in place, and every change is a pull request that can be reverted. A published post is only changed for a factual error or a legal or security requirement, apart from a one-time revision of the older texts; a glossary entry may be updated at any time. Better rules apply to future texts.

## Navigation and look

The pages follow the light or dark mode of the device. Five areas lead through them: Start, Applications, Glossary, Journal and About (`/de/`, `/de/projekte/`, `/de/glossar/`, `/de/journal/`, `/de/ueber-mich/`; English `/en/`, `/en/projects/`, `/en/glossary/`, `/en/journal/`, `/en/about/`). There is one navigation in three forms (`css/header.css`): in the header on wide screens, a tab bar at the bottom on phones, a labelled menu in between and when enlarged text leaves too little room. A page below an area starts with a link back to it. Each project keeps its colour on cards, journal rows and filters. All of it is plain HTML and CSS; no script.

The look is called "Magazin und Welle"; its rules and drawings live in the design system. Every page starts with a warm field closed by one band of four parallel strands in the project colours (`partials/wave.html`, from the design system). Below, a reading column stands beside one coloured card (`.cols`, `.card`), on phones the card follows the text. Lists are rows with lines. Playfair Display (bold italic) stresses a few words only: `titleAccent` on the home page and `outcomeAccent` on a project page name words of the title or outcome (`partials/accent.html`), and the headings of the side cards use it.

The figure Indi stands once in the head of a page (`partials/indi.html`), with one pose per kind of page: waving (home), exploring with binoculars (applications), doubting (questions), reading (glossary), puzzling (glossary entry), experimenting (post) and friendly (journal). An entry or a post can name another pose from `themes/attention-matters/assets/images/indi/` in its front matter as `figure`; explaining and skeptical are kept for that. A name without a file fails the build. Pages with a project mark or the portrait in that place, and the legal pages, go without.

A glossary term links to the worked example of an application that carries its key (`example.id` in the application's front matter), the example links to the posts that use it, the card beside it back to the term, and every post links to its application (`partials/practice-card.html`). A term's side column also lists every post and entry that links to it, newest first.

A glossary entry can carry more, all of it optional and written in the editorial process, never derived from the text:

| Front matter | Shown as |
| --- | --- |
| `question`, `questionAccent` | Heading in the reader's words and the words of it in italics; the term moves to the line above |
| `short` | Definition below the heading, with the term marked; take it out of the text, so that it stands on the page once |
| `figure` | Pose of Indi beside the term, `themes/attention-matters/assets/images/indi/<figure>.webp`; `puzzling` without it |

Without them the term is the heading and the text stays whole; `tools/test_glossary_page.py` builds both forms.

The home page follows the questions of its main visitor, someone with a role to fill: claim, leading question and lead (`question`, `lead`: am I right here?), profile card with contact (`card`: who is this?), the questions (are these my questions?), applications (what came out of it?) and journal (how does he work?). The questions and their answers live on one page, `content/<lang>/fragen.md` (`/de/fragen/`, `/en/questions/`), one `##` heading with a fixed anchor per question; the home page shows each question as a row that opens a teaser (the first sentences of the answer, taken from this page at build time, so an answer starts with its main point) and a link to the full answer. A `###` question deepens the one above it and appears on this page only. Links there use `relref`, so the build fails if a target is missing or not published yet.

After every journal post, in every tab of a project page and on the applications, questions and architecture page, one invitation to get in touch follows the text (`partials/contact-invite.html`, wording in `i18n/`, address from the home page's `contact`). *Email* opens a draft in the visitor's mail program that names the page by title, passage or tab where there is one, and canonical address; the address also stands beside the button to copy; the visitor can change everything and sends it themselves. The site neither sends nor stores a message. `tools/check_sites.py` checks that the invitation stands there once and that the draft names the right page.

The texts of the About page live in the home page's front matter: `about` and `seeking` (profile), `card` (short version for the profile card on the home page), professional experience (`experienceLabel`, `experience`) and "Why a lab?" (`storyLabel`, `why`, `lab`, `story`). The journal filter by project is a page per project, `/<lang>/journal/<project>/`; nginx redirects the old addresses `/<lang>/projects/<project>/` there (301).

## Web analytics

The pages count views and clicks on contact links with Umami, run by ourselves (ADR-0037 and ADR-0038 in fruehlux). `themes/attention-matters/static/js/count.js` is the only script: it sends the page address, the domain a visit comes from, `utm_` parameters and the events `contact-email`, `contact-phone`, `contact-linkedin` and `contact-github` to `/api/send` on the same domain. No cookies, and nothing sent with Do Not Track or Global Privacy Control, from browsers under remote control (`navigator.webdriver`, such as our own browser tests) or after the opt-out. The opt-out is for the owner's own visits: a choice on the page `/opt-out/`, which is linked nowhere, kept in the browser's localStorage (`am-count`) and the only thing the script stores; the page is not counted itself and is closed to all crawlers and AI assistants (`robots.txt`, plus `noindex`). The privacy statement describes what is sent; change both together. It does not mention the opt-out, because visitors are not offered it. A site takes part through `[params.analytics]` in its `hugo.toml` (`website`: ID in Umami, `domain`); without it no script is loaded.

To recognise a source, add for example `?utm_source=linkedin` to a link.

## Search engines and AI assistants

attentionmatters.dev is open to search engines (owner, 2026-12-12). Every page names its canonical URL and its other language (`hreflang`, with the English page as `x-default`); Hugo writes a sitemap per language and an index at `/sitemap.xml`. A page with `robots: "noindex"` and `sitemap: {disable: true}` in its front matter stays out (the legal texts). `static/robots.txt` lets AI assistants search and cite the pages but keeps crawlers that collect training data out. `/llms.txt` ([llmstxt.org](https://llmstxt.org/)) is built from the English home page: projects, journal posts and contact, as plain text.

A page can carry `seoTitle` and `seoDescription`, its title and text for search results; the visible heading stays `title`, the visible text `description`. The journal per application takes both from `i18n/`. `tools/check_sites.py` fails if two pages of one language share a title or a description.

**Addresses stay.** The address of a page comes from its file name, never from its title. When a page is removed or renamed, its old address gets a permanent redirect to an equivalent page (`deploy/nginx.conf`) and a line in `deploy/moved.txt`; without an equivalent page it stays a 404 (`-` in the list). The image workflow builds the state before the change and fails if one of its addresses no longer answers (`tools/check_addresses.py`). `tools/check_sites.py` fails if canonical, `hreflang`, sitemap and robots.txt contradict each other.

## Layout

| Path | Content |
| --- | --- |
| `themes/attention-matters/` | Shared theme: design tokens, fonts (Fira Sans, Fira Code, Playfair Display, SIL Open Font License, self-hosted), brand marks, layouts. Source of truth for the design is `docs/brand/` in the brand repository. |
| `sites/<domain>/` | One Hugo project per domain: `hugo.toml` (title, mark, languages, projects, menus) and `content/de/`, `content/en/`. |
| `deploy/nginx.conf` | Serves each site by host name on port 8080; unknown hosts get 404; language redirect by `Accept-Language`, permanently to German for requests without one, such as search engines (ADR-0039 in fruehlux); strict Content-Security-Policy (scripts and connections only from the own domain). |
| `Dockerfile` | Builds every site with the pinned Hugo release, then copies them into an unprivileged nginx image. |
| `editorial/` | Inventory of the journal and glossary texts: their sources and reviews. |
| `docs/factory.md` | Building blocks shared with the other projects and their status |
| `tools/` | The shared quality gate (`gate.sh`), attribution removal and public write guard, the site checks and the translation tool `translate.py`. |

## Add a project page

1. Copy `sites/attentionmatters.dev/content/de/fruehlux.md` to `<project>.md` and change its front matter and texts; the English page follows from the workflow *Translate*. `mark` picks the logo and accent colour; add the mark to `themes/attention-matters/assets/marks/` and its favicon to `static/favicons/`.
2. Add a tile to `params.projects` in `sites/attentionmatters.dev/hugo.toml` with `page = "/<project>"`; its text is the page's `outcome`.
3. If the project has its own domain, add a redirect to the page in fruehlux (`apps/redirects/`).

A site on its own domain (a folder under `sites/`, a line in the map in `deploy/nginx.conf`, an `Ingress` in fruehlux) is for a product that is more than a project page.

## Architecture pictures

The pictures in the tab *Architecture* and on the page `/de/architektur/` are drawn by `tools/pictures.py` from the models in `pictures/` and compared with the code of the public repositories every day (workflow *Pictures*). How to change one: [`docs/pictures.md`](docs/pictures.md).

## Outcome figures

The workflow *Outcome figures* runs daily and writes `sites/attentionmatters.dev/data/outcome.json` with the public figures from Prometheus on the owner's NAS (ADR-0034 in attentionmatters-dev/fruehlux): for fruehlux availability over 30 days, rebuild time, deployment time and open critical findings of the nightly scan; for klarflux the share of successful runs and precision; for WuffChat answer quality and the safety test of its weekly evaluation; plus a status per project at export time (fruehlux: every public address answers; WuffChat: the chat answers; Klarflux: the last run is at most 26 hours old). It joins the tailnet under `tag:metrics` through a Tailscale trust credential for this repository's `main` branch (repository variables `TAILSCALE_METRICS_CLIENT_ID` and `NAS_TAILNET_ADDRESS`), opens a pull request with a token of the GitHub App `am-sites-bot` and merges it once the checks are green. The project pages show the figures in the tab *Leistung*, the tiles show the status.

## Checks

```bash
tools/install_hugo.sh ~/.local/bin   # pinned, checksum-verified Hugo
tools/check.sh                       # build, site rules, Hugo pin, tests, quality gate (needs uv)
```

CI runs the same checks, a secret scan (gitleaks) and builds the image. It smoke-tests the image as fruehlux runs it (non-root, read-only) and, on `main`, publishes it to `ghcr.io/attentionmatters-dev/sites` with the tags `sha-<commit>` and `main-<YYYYMMDDHHMMSS>-<short sha>`. It then starts the delivery in fruehlux (ADR-0025 there); `/version` answers with the commit that is live.

**Scheduled posts.** Hugo leaves a post out until its `publishDate`, so it appears only with an image built after that moment. The workflow *Publish due posts* runs several times a day, compares the posts that are due with the live website (`tools/check_due.py`) and builds the image again when one is missing, without a new commit. The date sets the day, not the hour: GitHub may start scheduled runs late, and the new image still has to be deployed by fruehlux. A post missing for more than 18 hours fails the run.

## Tools

Built with Claude Code.
