# Kawori Linux — design system

This document is the design contract for `kaworilinux.org`. It describes the
existing site honestly, sets the direction for the redesign, and gives the rules
that later edits should follow. It is intentionally about the website, not the
distribution.

## 1. Audit of the existing site

### What the site is

- Static HTML, CSS and JavaScript under `site/`, published by GitHub Pages.
- No build step, no framework, no analytics. Fonts and assets are self-hosted.
- 23 public pages: home, Why, Install (four pages), Docs (index plus eleven
  pages), FAQ, Troubleshooting, Download, Packages, the generated repository
  index, Contact, Donate and 404.
- A system-aware light/dark theme, with an explicit choice stored in
  `localStorage`.
- A signed pacman repository and testing images are linked from the site. The
  project is pre-alpha and the ISOs are testing builds.

### What is already working

- The Hanami identity is clear: the three-armed mark, the magenta/purple/red
  stripe, plum surfaces and warm paper.
- The logo, wallpapers and typefaces are real project assets. The site does not
  rely on stock imagery.
- The writing is specific, opinionated and honest. The pre-alpha status is not
  hidden.
- Semantic landmarks, a skip link, visible focus styles, reduced-motion
  handling and a no-JavaScript fallback already exist.
- The documentation is broad and the content is worth keeping. The redesign
  must not turn it into marketing copy.

### What is not working

- The primary navigation has nine items plus two icon controls. It is crowded on
  desktop and becomes a long list on mobile.
- The 960px container makes the site feel like a narrow blog. Large screens are
  mostly empty.
- Every content page repeats the same dark plum hero. The repetition flattens
  the hierarchy and leaves less contrast for the homepage.
- The homepage feature grid gives the installer a tall, mostly empty purple
  panel while the other two items are squeezed. The grid is driven by the
  template, not by the content.
- The type scale is small and inconsistent. Body text, section headings and
  metadata sit too close together in size.
- Links are bold but not underlined, which makes them harder to identify in
  running text.
- Documentation sidebars show a page table of contents but not the current
  section, and on mobile the TOC can be longer than the page introduction.
- There are no breadcrumbs and no previous/next navigation through the
  documentation.
- Code blocks have no copy action. Installation commands and checksums are the
  main thing people come to copy.
- The wiki index is a two-column list that leaves awkward gaps when sections
  differ in length. The redesign keeps the directory format, adds a filter and
  makes the four groups easier to scan.
- The package list is a single long column. The repository page repeats the
  same page chrome by hand in `scripts/build-repo-page.py`.
- Tables are readable on desktop but rely on horizontal scrolling on phones
  without any visual cue.
- The footer is a thin link row. It does not help someone who is lost in the
  documentation.
- The site has no inventory of its own design rules, so changes drift.

### Constraints

- Keep the static architecture and the existing file layout.
- Keep every page, link, command, download and factual claim.
- Do not invent releases, dates, hardware support, desktop support, package
  counts, testimonials or benchmarks.
- Keep the Hanami palette, mark, stripe and wallpapers.
- Keep the project voice: a maintainer writing for other technical people, not
  a product marketer.
- Preserve light/dark behaviour, keyboard access and no-JavaScript use.
- Do not add a tracking script, a font CDN or a UI framework.

## 2. Direction

**A technical field manual for a small distribution.**

Kawori is not a SaaS product. The site should feel like a well-set manual for a
system you can inspect: warm paper, plum ink, mono metadata, numbered sections,
hairline rules and one strong image when it is the actual product. The Hanami
mark and stripe are the identity. The honesty is the personality.

The page should read as though it was made by the same person who maintains the
installer. It should not read as though a landing-page generator was pointed at
a Linux distribution.

### What we keep

- Hanami magenta `#d45c92`, Hanami purple `#ab76e4`, Hanami red `#d64f5d`.
- Wordmark plum `#3a1f38` and the darker header/footer plum.
- Warm paper and the existing light/dark relationship.
- Space Grotesk for display, Noto Sans for reading, Noto Sans Mono for data.
- The logo, wordmark, lockup and wallpaper files.
- The existing content and page inventory.

### What we change

- Navigation becomes six top-level destinations with grouped panels.
- The container widens to 1200px; documentation keeps a readable measure.
- Inner pages get a light, editorial title block instead of another full dark
  hero. Dark plum is reserved for the homepage hero, the Hanami section and the
  footer, so it has weight again.
- The homepage becomes a specification, not a feature-card grid.
- Documentation gets breadcrumbs, active TOC state, a mobile contents
  disclosure and previous/next links.
- Code blocks get a copy action; the wiki index gets a real filter.
- The footer becomes a directory with status and licence information.

### What we reject

- Purple or blue gradient text, glass panels, floating pills, blobs and glow.
- A three-card feature grid with icons in rounded squares.
- Invented metrics, fake terminal output, fake screenshots or fake testimonials.
- Scroll-jacking, parallax, cards that fade in on scroll, looping tickers and
  decorative motion.
- A generic "modern SaaS" hero with a centred headline and a dashboard mockup.
- Rounding every surface. Kawori is square, ruled and printed.

## 3. Information architecture

Primary navigation, left to right:

1. **Install** — overview, `kawori-install`, manual installation, partitioning.
2. **Download** — the testing images and checksums.
3. **Docs** — the wiki index and every documentation page.
4. **Packages** — the signed overlay and repository.
5. **Project** — why Kawori exists, roadmap, source, contact.
6. **Support** — FAQ, troubleshooting and optional donations.

The logo is the home link. On mobile, the drawer adds an explicit Home link and
a pre-alpha status note. The footer repeats the whole directory in four groups:
Install, Documentation, Project, Support.

Documentation order for previous/next navigation:

`Architecture → Native OpenRC → Packages and repositories → rei → Desktops and
the rice → Services → Package repository → Building → Testing → Command
reference → Roadmap`

Installation order:

`Installation overview → The Kawori installer → Partitioning and manual layout →
Manual installation`

Breadcrumb conventions:

- `Home / Install / …`
- `Home / Docs / …`
- `Home / Project / Why Kawori`
- `Home / Packages` and `Home / Packages / Repository`
- `Home / Download`
- `Home / Support / FAQ`, `Troubleshooting`, `Contact`, `Donate`

## 4. Colour

The values are the existing Hanami palette, with a few additions only where the
old CSS lacked a role. The palette is not replaced.

### Light

| Token | Value | Role |
| --- | --- | --- |
| `--paper` | `#e7e0d5` | alternate section ground |
| `--surface` | `#f7f3ec` | page and reading ground |
| `--surface-raised` | `#fbf8f2` | hovered rows and inset panels |
| `--ink` | `#20141e` | strongest text |
| `--text` | `#382734` | body text |
| `--muted` | `#5f4d5b` | metadata and secondary text |
| `--rule` | `rgba(58, 31, 56, 0.2)` | hairlines |
| `--plum` | `#2b1829` | header, footer, dark bands |
| `--plum-deep` | `#1a0e19` | deepest ground |
| `--plum-soft` | `#3a1f38` | dark section variation |
| `--red` | `#b32334` | action, links, focus |
| `--red-hover` | `#8d1a28` | action hover |
| `--magenta` | `#d45c92` | brand accent |
| `--purple` | `#ab76e4` | brand accent |
| `--hanami-red` | `#d64f5d` | brand accent |

### Dark

The existing dark palette is kept: `#1d151d` ground, `#241a24` surface,
`#e9dfe6` text, `#fbf4f8` strong text, `#b8a4b3` muted, `#151017` header and
footer, `#2a1728` dark band, `#e78ab4` links and `#c08cf0` focus.

### Rules

- Headings are set in ink, not accent colour. Accent is for labels, rules,
  links, actions and state.
- White text on `#d45c92` is not used for body copy. Magenta is a mark and a
  rule, not a reading background.
- The Hanami stripe is a 3–4px edge or a small progress rule. It is not a
  background wash.
- Muted text must stay at 4.5:1 or better. Body text is `--text` on `--surface`
  (12.5:1) and muted is 5.7:1 in light mode and 7.2:1 in dark mode.
- The purple in the palette is brand, not a generic AI purple. It appears in the
  mark, the stripe and small accents, never as the primary action colour.
- Action red is the only filled button colour. There is one filled button per
  view where possible.

## 5. Typography

| Role | Family | Size | Weight | Notes |
| --- | --- | --- | --- | --- |
| Display / H1 | Space Grotesk | `clamp(2.75rem, 5.4vw, 4.5rem)` | 500 | tight tracking, 1.02 line height |
| Page H1 | Space Grotesk | `clamp(2.25rem, 4vw, 3.25rem)` | 500 | 1.05 |
| H2 | Space Grotesk | `clamp(1.9rem, 3.1vw, 2.6rem)` | 500 | 1.1 |
| H3 | Space Grotesk | `1.45rem` | 500 | 1.2 |
| Lead | Noto Sans | `clamp(1.08rem, 1.4vw, 1.25rem)` | 400 | 1.6, max 62ch |
| Body | Noto Sans | `1rem` / prose `1.0625rem` | 400 | 1.7 |
| Small | Noto Sans | `0.875rem` | 400 | 1.55 |
| Label | Noto Sans Mono | `0.75rem` | 500 | 0.08em tracking, uppercase |
| Code | Noto Sans Mono | `0.875rem` | 400/500 | 1.7 |

- Two families plus the mono face. No fourth family.
- Sentence case for headings and navigation. Uppercase is limited to short
  mono labels such as `PRE-ALPHA`, `01 / INSTALL` and table headers.
- Paragraphs measure 62–70 characters. Documentation prose is capped at 76ch,
  and the default is closer to 68ch.
- No gradient text. No text baked into images.
- Numbers in tables and metadata use `font-variant-numeric: tabular-nums`.

## 6. Spacing and layout

Spacing scale: `4, 8, 12, 16, 24, 32, 48, 64, 96, 128` px, exposed as
`--s-1` through `--s-10`.

- Page gutter: `clamp(20px, 4vw, 48px)`.
- Content width: 1200px maximum.
- Reading measure: 68ch; documentation article maximum 76ch.
- Documentation grid: `220px minmax(0, 1fr)` with 56px gap.
- Header height: 68px desktop, 60px mobile.
- Hero padding: 88px top, 88px bottom desktop; 56px/48px mobile.
- Section padding: 80px desktop, 56px mobile. Dense sections use 56px/40px.
- Hairline: 1px `--rule`. Section rules span the content width, not the viewport,
  except the Hanami stripe and the header/footer edges.
- No shadows on surfaces. The only shadow allowed is none. Depth comes from
  grounds and rules.
- Radius scale: `0` for sections, panels and cards; `2px` for inline code and
  controls; `999px` is not used except for a status dot.
- The homepage uses asymmetric 12-column compositions. Documentation uses a
  fixed sidebar and a readable article column.

### Breakpoints

- 1160px: tighten the header and hero.
- 1024px: switch to the mobile navigation; stack the homepage spec sheet.
- 900px: stack the documentation sidebar above the article; make the TOC a
  disclosure.
- 700px: single-column compositions, larger tap targets.
- 480px: reduce display sizes and footer columns to one or two.

## 7. Components

### Header

- Sticky plum bar with a 3px Hanami stripe at the bottom.
- Brand lockup at 22–24px height.
- Six top-level destinations. Groups use native `<details>` with a button-like
  summary and a flat panel.
- The current group is marked with a 2px inset magenta rule. The current direct
  link uses `aria-current="page"`.
- Theme toggle and GitHub icon on the right. Both have accessible names.
- Mobile drawer: full-width panel below the header, grouped links, Home link and
  a pre-alpha note. Escape closes it; focus returns to the toggle.

### Page title block

Light paper, 56px top and 48px bottom on desktop. Contains a breadcrumb, a mono
eyebrow, the H1 and a lead. The Hanami mark is a watermark at low opacity on the
right, never behind text. A hairline closes the block.

### Buttons

- One filled red primary. One outlined secondary. Both square, 44px high, 16px
  label, 20px side padding.
- Hover darkens the fill; active moves down 1px. No scale, glow or gradient.
- Full-width on phones when they stack.
- Text links inside prose are underlined, not just bold.

### Ruled rows

The replacement for feature cards: a full-width link row with a number, a
kicker, a title, body copy and a right-hand action. Rows are separated by 1px
rules and a 4px colour bar marks the section. Rows do not have rounded corners
or shadows.

### Specification sheet

The homepage hero's right column. A bordered plum panel with a header row, a
definition list of facts and a source footer. It is a real summary of the
distribution, not fake terminal output.

### Documentation sidebar

- Sticky below the header on desktop.
- A mono `ON THIS PAGE` label and a list of anchors.
- The current section gets a 2px red left rule and `aria-current="location"`.
- On mobile the list becomes a `<details>`-like disclosure created by script. It
  is visible by default without JavaScript.

### Callouts

Ruled paper boxes with a 3px left border. `warn`/`danger` use Hanami red,
`info` uses Hanami purple. The label is mono uppercase. No icons are added just
to fill space.

### Code blocks

Dark plum block, 1px border, 20px padding, horizontal scroll. A copy button is
added by JavaScript; it copies the code text and announces success. The block
remains fully usable without JavaScript.

### Tables

Hairline rules, paper header row, 15px text, tabular numbers. Wrapping long
checksums is allowed. Horizontal scrolling remains for wide tables, with a
visible scrollbar and keyboard access.

### FAQ

Details rows with a thin rule, a large question in Space Grotesk and a plus/minus
indicator. The first item may be open. A jump navigation block appears near the
top of the FAQ because the page has six sections.

### Footer

A four-column directory on plum, with the brand, a one-sentence description and
a status line. The legal row contains copyright, licensing, independence and the
Linux trademark note. No social buttons that do not exist. No `kiyra.dev` link
outside the contact page and maintainer FAQ answer.

## 8. Motion

- One entrance on the homepage hero: 350–450ms, opacity and 8px translate,
  staggered by 60ms. It runs once.
- Hover and focus transitions: 120–160ms, colour, background, border or
  text-decoration only.
- No scroll-triggered reveals. No parallax. No scroll-jacking. No infinite
  animation.
- The active TOC marker and nav underline may transition.
- All motion is disabled or reduced under `prefers-reduced-motion: reduce`.
- No cursor effects, marquees, tickers or auto-advancing carousels.

## 9. Accessibility

- One `<main>`, one primary `<nav>`, one `<header>` and one `<footer>` per page.
- The skip link is the first focusable element.
- Every icon-only control has an accessible name.
- Focus is a 2px accent outline with a 2px offset; it is never removed.
- Heading order is h1 → h2 → h3. The homepage h1 is the only h1.
- Links in prose are underlined and distinguishable without colour alone.
- Tables have header cells and scope where a header is a row label.
- The mobile menu reports state with `aria-expanded`; opening it moves focus to
  the first item, and Escape closes it and returns focus to the toggle.
- The TOC disclosure reports state; the current section uses
  `aria-current="location"`.
- Copy buttons use `<button>` and announce their result in a polite status
  element.
- The FAQ uses native `<details>`.
- Contrast: body text at least 4.5:1, large text and UI at least 3:1. Text is
  never placed on the magenta or purple brand colours.
- Images have real alt text; decorative watermarks are CSS pseudo-elements.
- `prefers-reduced-motion` is honoured.

## 10. Content rules

These repeat the project rules in `README.md` because the design depends on
them.

- The project is **pre-alpha**. Testing ISOs are unsigned development builds,
  not a release. Say it where it matters, not on every page.
- Do not invent release dates, signed images, compatibility, support policies,
  package counts, benchmarks or user numbers.
- Artix is the base; Kawori is the overlay and the first-week work.
- Native OpenRC, no systemd. No telemetry, account wall, age gate or AI in the
  base system.
- XFCE is the default desktop. Plasma, Cinnamon, MATE, LXQt and Hyprland are
  installer profiles. Hyprland is online-only. `none` is a profile.
- `rei` is a libalpm-backed package manager, not a wrapper around pacman.
- The repository is signed with a development key. It is not production trust.
- `https://kiyra.dev` belongs in maintainer metadata, the contact page and the
  maintainer FAQ answer. Do not put it on the homepage or in primary navigation.
- If a page is unfinished, say so. Do not fill it with placeholder claims.

## 11. Implementation map

| Area | File |
| --- | --- |
| Global tokens, components, responsive rules | `site/assets/css/style.css` |
| Theme, navigation, TOC, copy and filter behaviour | `site/assets/js/site.js` |
| Homepage composition | `site/index.html` |
| Shared header, footer, breadcrumbs and page title blocks | all `site/**/*.html` |
| Wiki index filter | `site/wiki/index.html` |
| Repository page chrome | `scripts/build-repo-page.py`, `scripts/repo-index-template.html` and generated `site/repo/index.html` |
| Project documentation | `README.md`, this file |

## 12. Review checklist

Before shipping a change:

- [ ] The page still works with JavaScript disabled.
- [ ] The light and dark themes both pass contrast checks.
- [ ] 390px, 768px, 1024px and 1440px have no horizontal overflow.
- [ ] The header, breadcrumb, sidebar and footer links resolve.
- [ ] No content was removed and no fact was invented.
- [ ] No new page claims a stable release or signed image.
- [ ] Reduced motion removes the entrance and transitions.
- [ ] The page has one h1 and a sane heading order.
- [ ] Code blocks can be selected and copied.
- [ ] Tables scroll without trapping keyboard focus.
- [ ] The design still reads as Kawori, not as a generic product page.
