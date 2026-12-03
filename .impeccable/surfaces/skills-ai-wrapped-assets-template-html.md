---
version: 1
slug: "skills-ai-wrapped-assets-template-html"
primary_target: "skills/ai-wrapped/assets/template.html"
related_targets: []
---

# Surface: AI recap story + share poster

Scope: `skills/ai-wrapped/assets/template.html`, the tappable vertical story (mobile-first, 390×844) and the closing share poster exported as 1080×1920 PNG. Mode: Experience.

Audience/job: someone looking back on a year of chatting with AI, phone in hand, who wants to recognize themselves and post the poster to a story. Content comes only from their own export (stats.json) plus optional narrative.json. Constraints: see PRODUCT.md and CLAUDE.md (single HTML, jsdelivr only, works without CDN, i18n, "estimasi" labels, reduced motion).

Masthead: **OBROLAN** (decided 2026-12-03, kept on the 2026-12-03 redesign). Chat titles never appear on the poster.

Phase 3 scope (owner, 2026-12-03): backlog slides "Begadang" (late_night) and busiest vs quietest month, plus a runtime "tanpa nama" toggle that drops the name from the poster. Sound deferred.

Redesign (owner, 2026-12-03): the magazine world is replaced by the owner's **Rekap** design system (claude.ai artifact `cce0acb7-3d96-4f48-a451-916b7f845a68`, read-only source). UI copy drops the magazine vocabulary (folio, edisi, poster sisipan) for Rekap's pill + `n/total` count; i18n keys stay in parity.

## Direction contract

THESIS: The year with AI as a run of dark, grainy recap slides, one idea per slide, each lit by a blurred aura at its edges with the number or headline glowing softly in the middle. The pinned system's own arrangement; nothing from the old magazine world (fields, plates, halftone, stickers, folio) survives.

OWN-WORLD: Rekap tokens exactly: ground #141414 with film grain, auras (arcs, flow, prism, halo, glow) in aura-violet/moss/ember/ice, one text tone per slide (lavender, lime or coral), ink #f5f2ea and ink-muted, glass pills for every edge element, ground-raised cards at radius-lg/md. Unbounded for headlines and numbers, Plus Jakarta Sans for sentences. Numbers centred with a thin glow; lists left-set.

STORY: The visitor taps through cover, first chat, guess, minutes (estimasi) with totals, topics, projects, longest chat, late night, rhythm, busiest and quietest month, top words and persona, recognizes their year, and ends on the summary card, which repeats the year's numbers, and saves or shares it.

FIRST VIEWPORT: Cover fills 390×844 on ground with the arcs aura at top and bottom. Top row: glass pill (bars, OBROLAN year) left, count pill 1/n right. Centre: the user's name in headline-xl lavender, one lead line, sources caption. Bottom: glass swipe pill "Ketuk untuk mulai" with the arrow button. A tap or → turns the slide.

FORM: seed: none (pinned) "pakai desain system ini saja https://claude.ai/artifact/SJMPTfcdKLfGee5HWJUzgf ulang semuanya". Story-scale port of the system's 1080×1920 story canvas; the PNG poster is its SummaryCard recipe.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
