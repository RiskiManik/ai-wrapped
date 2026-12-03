---
version: 1
slug: "skills-ai-wrapped-assets-template-html"
primary_target: "skills/ai-wrapped/assets/template.html"
related_targets: []
---

# Surface: AI recap story + share poster

Scope: `skills/ai-wrapped/assets/template.html`, the tappable vertical story (mobile-first, 390×844) and the closing share poster exported as 1080×1920 PNG. Mode: Experience.

Audience/job: someone looking back on a year of chatting with AI, phone in hand, who wants to recognize themselves and post the poster to a story. Content comes only from their own export (stats.json) plus optional narrative.json. Constraints: see PRODUCT.md and CLAUDE.md (single HTML, jsdelivr only, works without CDN, i18n, "estimasi" labels, reduced motion).

Masthead: **OBROLAN** (decided 2026-12-03). Chat titles never appear on the poster.

Phase 3 scope (owner, 2026-12-03): backlog slides "Begadang" (late_night) and busiest vs quietest month, plus a runtime "tanpa nama" toggle that drops the name from the poster. Sound deferred.

## Direction contract

THESIS: The year with AI is published as one special year-end issue of a pop magazine: cover, departments, a chart, a quiz result, and a pull-out poster. It refuses the category default of dark grain, blurred neon blobs and one giant centered number per screen.

OWN-WORLD: Glossy white stock printed in process ink: hot magenta, process yellow and cyan as full-bleed page fields, black ink type. Visible misregistration on display type, halftone dots as tone, sticker bursts for highlights, folio and issue number on every page. The user's own typed words always sit in straight quotes, apart from the editorial voice. Numbers are tabular, and labels sit directly on their data.

STORY: The visitor opens the cover, flips through departments (first chat, minutes (estimasi), topics chart, projects, longest chat, rhythm, words, quiz persona) and recognizes their year. They end on the pull-out poster, which carries one line from every department, and save or share it.

FIRST VIEWPORT: The cover fills 390×844. The masthead runs across the top third at full width. The user's name is the cover star in huge type. Three or four cover lines with real numbers, a "BONUS POSTER" sticker, issue/year and folio sit along the edges. A tap or the → key turns the page. No sound control (deferred by the owner 2026-12-03: no clearly licensed audio).

FORM: Indonesian teen/pop magazine year-end special, grounded candidate 3 of 7 (assigned by roll). seed:d72579fb7239befb. Raises: strict folio sequence (film), user's words in quotes (quote grammar), poster as the issue's fast version (wildstyle), displacement page-turn (ebru), tabular numbers with labels on data (detector).

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
