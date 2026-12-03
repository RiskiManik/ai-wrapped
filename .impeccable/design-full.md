---
name: OBROLAN
description: A year with AI as a run of dark, grainy recap slides, one idea per slide, ending in a 1080x1920 summary card.
colors:
  ground: "#141414"
  ground-raised: "#222225"
  glass: "rgba(46,46,58,.78)"
  ink: "#f5f2ea"
  ink-muted: "#a9a59d"
  on-accent: "#141414"
  lavender: "#a7a2f7"
  lime: "#c8ee7c"
  coral: "#f4a48f"
  aura-violet: "#5a3ee0"
  aura-moss: "#5f8f2e"
  aura-ember: "#e5553f"
  aura-ice: "#a6ecf0"
  hairline: "rgba(244,164,143,.55)"
typography:
  mega-number:
    fontFamily: "Unbounded, Arial Black, system-ui, sans-serif"
    fontSize: "calc(300 * var(--u))"
    fontWeight: 800
    lineHeight: 0.88
    letterSpacing: "-0.04em"
    fontFeature: "'tnum' 1"
  stat-number:
    fontFamily: "Unbounded, Arial Black, system-ui, sans-serif"
    fontSize: "calc(168 * var(--u))"
    fontWeight: 800
    lineHeight: 0.95
    letterSpacing: "-0.03em"
    fontFeature: "'tnum' 1"
  headline-xl:
    fontFamily: "Unbounded, Arial Black, system-ui, sans-serif"
    fontSize: "calc(92 * var(--u))"
    fontWeight: 700
    lineHeight: 1.04
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "Unbounded, Arial Black, system-ui, sans-serif"
    fontSize: "max(20px, calc(68 * var(--u)))"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.015em"
  title:
    fontFamily: "Unbounded, Arial Black, system-ui, sans-serif"
    fontSize: "max(17px, calc(50 * var(--u)))"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.01em"
  lead:
    fontFamily: "Plus Jakarta Sans, system-ui, sans-serif"
    fontSize: "max(17px, calc(42 * var(--u)))"
    fontWeight: 500
    lineHeight: 1.3
  body:
    fontFamily: "Plus Jakarta Sans, system-ui, sans-serif"
    fontSize: "max(15px, calc(34 * var(--u)))"
    fontWeight: 400
    lineHeight: 1.4
  caption:
    fontFamily: "Plus Jakarta Sans, system-ui, sans-serif"
    fontSize: "max(13px, calc(28 * var(--u)))"
    fontWeight: 500
    lineHeight: 1.35
  label:
    fontFamily: "Plus Jakarta Sans, system-ui, sans-serif"
    fontSize: "max(12px, calc(24 * var(--u)))"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "0.02em"
rounded:
  none: "0"
  md: "28px"
  lg: "44px"
  pill: "999px"
spacing:
  space-1: "8px"
  space-2: "16px"
  space-3: "24px"
  space-4: "40px"
  space-5: "64px"
  space-6: "96px"
  safe-edge: "80px"
  stage-y: "56px"
  safe-story: "250px"
components:
  topic-pill:
    backgroundColor: "{colors.glass}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    height: "max(30px, calc(56 * var(--u)))"
    padding: "0 max(12px, calc(24 * var(--u)))"
  button-round:
    backgroundColor: "{colors.glass}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    size: "max(44px, calc(88 * var(--u)))"
  swipe:
    backgroundColor: "{colors.glass}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 0 0 max(16px, calc(40 * var(--u)))"
  cta:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.pill}"
    height: "max(48px, calc(96 * var(--u)))"
    padding: "0 max(24px, calc(64 * var(--u)))"
  cta-ghost:
    backgroundColor: "{colors.glass}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    height: "max(48px, calc(96 * var(--u)))"
    padding: "0 max(24px, calc(64 * var(--u)))"
  estimate-badge:
    backgroundColor: "{colors.glass}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    height: "max(24px, calc(44 * var(--u)))"
    padding: "0 max(10px, calc(20 * var(--u)))"
  title-card:
    backgroundColor: "{colors.ground-raised}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: "max(14px, calc(32 * var(--u))) max(18px, calc(40 * var(--u)))"
  toggle:
    backgroundColor: "{colors.glass}"
    rounded: "{rounded.pill}"
    width: "48px"
    height: "28px"
  toggle-on:
    backgroundColor: "{colors.lime}"
    textColor: "{colors.on-accent}"
---

# Design System: OBROLAN

## Overview

**Creative North Star: "The Lit Recap"**

The year with AI is told as a run of dark, grainy recap slides. Each slide carries one idea: a number, a headline or a list. Light enters only at the edges, as a blurred aura in violet, moss, ember and ice, and the middle of the slide stays dark for the type. The figure or headline in the centre glows faintly in its own colour; everything else is quiet. The vocabulary comes from the owner's Rekap design system, ported from its 1080x1920 story canvas to a tappable 390x844 story, and its SummaryCard recipe becomes the PNG the user shares.

Density is low and deliberate. Ground (#141414) covers most of every slide, film grain sits over everything at 22% overlay so the colour reads as print rather than flat screen, and one text tone (lavender, lime or coral) owns each slide. Small edge furniture (topic pill, page count, navigation) always floats on glass pills, never directly on the aura.

The world is dark, warm-neutral and soft-edged. None of the earlier magazine world (fields, process plates, halftone, stickers, folio) survives.

**Key Characteristics:**
- Near-black ground with film grain over the whole slide.
- One blurred aura per slide, at the edges, picked by slide type (arcs, flow, prism, halo).
- One text tone per slide; numbers and headlines centred with a thin self-coloured glow.
- Unbounded for figures and headlines, Plus Jakarta Sans for sentences.
- Glass pills for every edge element; ground-raised cards for anything held.
- Every size is a 1080px-canvas value multiplied by `--u`, with reading floors on small text.

## Colors

A near-black stage, three pastel text tones, and four saturated aura bands that never carry text.

### Primary
- **Lavender** (lavender): the opening tone. Cover name, teaser, late night, persona; also the bright band inside auras.
- **Lime** (lime): statements and numbers. First chat, minutes, longest chat, rhythm; the "on" state of the anonymous toggle.
- **Coral** (coral): lists and summaries. Topics, projects, months, top words, and every figure on the summary card.

### Tertiary (aura only)
- **Aura Violet** (aura-violet), **Aura Moss** (aura-moss), **Aura Ember** (aura-ember), **Aura Ice** (aura-ice): the bands of every aura, the glow blobs in the poster's media card, and the gradient fills of the list art squares. Decorative only.

### Neutral
- **Ground** (ground): the base of every slide and of the poster.
- **Ground Raised** (ground-raised): cards that hold something (the chat-title card, the poster's media card, list art behind its gradient).
- **Glass** (glass, translucent): every pill and button that floats over an aura.
- **Ink** (ink): running text, the CTA fill, the active row of a rank table, the peak bar of a chart.
- **Ink Muted** (ink-muted): captions, cell labels, axis ticks, the poster credit.
- **On Accent** (on-accent): text and knobs on any light fill (ink, lime, lavender, coral).
- **Hairline** (hairline, translucent coral): row rules in rank tables only.
- The page outside the framed desktop story is a darker backdrop (#0c0c0c), never used inside a slide.

### Named Rules
**The One Tone Rule.** Each slide sets one text tone (lavender, lime or coral). The statement or stat block (lead-in, figure, unit, note, lead and sub lines), list titles and items take that tone; the closing narrative line, card text and pill text are ink; captions, meta and grid labels are ink-muted. Never mix two accent tones in the text of one slide.

**The Aura Is Not Ink Rule.** aura-violet, aura-moss, aura-ember and aura-ice are only for light: auras, glow blobs and art squares. They never colour text, rules or controls.

**The Dark Text On Light Rule.** Anything set on a light fill (the ink CTA, the lime toggle) uses on-accent, never white.

## Typography

**Display Font:** Unbounded (with Arial Black, system-ui)
**Body Font:** Plus Jakarta Sans (with system-ui)

**Character:** A wide, heavy display face carries every number and headline; a friendly humanist sans carries the sentences around them. Both load as variable woff2 from jsDelivr with `font-display: swap`, and the page still reads on the fallbacks.

### Hierarchy
- **Mega number** (800, 300u, 0.88): one figure of one to three characters (a day, a count). Glow on.
- **Stat number** (800, 168u, 0.95): figures of four or more characters with thousands separators, and clock times. Glow on.
- **Cover name** (800, 184u, 0.95, from headline-xl): the user's name on the cover only, up to two lines, glow on.
- **Headline XL** (700, 92u, 1.04): teaser question and persona title; balanced wrapping, up to three lines.
- **Headline** (700, 68u, 20px floor): list and chart slide titles; the unit line under a stat ("menit").
- **Title** (700, 50u, 17px floor): item names in rank lists and tables, and the StatHero lead-in.
- **Grid figure** (800, 72u, 22px floor; 52u for word values): the two-column figures under a stat and on the summary.
- **Lead** (500, 42u, 17px floor): one sentence under a headline, at most two lines. When a block of copy is longer (the persona blurb), the lead takes its first sentence and the rest drops to an ink body line.
- **Body** (400, 34u, 15px floor, 1.4): explanations and the narrative line, about 32ch wide; one or two words picked out in bold.
- **Caption** (500, 28u, 13px floor): item meta, cell labels, axis ticks, sources.
- **Label** (700, 24u, 12px floor, +0.02em): pill text, swipe label, page count, chart tags, toggle label.

### Named Rules
**The Story Port Rule.** Every size is written in the system's 1080px canvas pixels and multiplied by `--u` (100cqw / 1080), so the story scales as one piece. Text that must stay legible on a 390px phone gets a floor: 15px body, 13px caption, 12px label, 17px lead and title, 20px headline. Display figures have no floor; they shrink with the frame.

**The Shrink Data, Cut Copy Rule.** User-supplied strings (name, topic and project labels, top words, persona, grid figures) shrink to fit their column and line cap (steps of 0.94, never below 12px; poster values fit between set maxima and minima). Authored copy is never shrunk to fit; it is cut instead.

**The Lead-In Rule.** A stat opens with a short sentence-case fragment in the display face at title size and the slide's tone, which reads straight into the figure ("Kamu ngobrol sekitar" then 15.624). It is part of the sentence, not a label: never uppercase, never tracked, never a category tag.

**The Tabular Figure Rule.** Every number uses tabular figures and the locale's separators (Intl), and clock times follow the locale (23.02 in Indonesian).

## Layout

Each slide is a full-bleed column: on phones it fills the viewport (100dvh); on wide screens it becomes a 390:844 frame, up to 920px tall, with 28px corners and the card-lift shadow, centred on the darker backdrop. The frame is a size container, so `--u` follows the frame, not the window.

Inside, a stage has three rows. The top row holds the topic pill (left) and the page count pill (right). The middle row is centred vertically and stacks its blocks with a 64u gap. The bottom row holds the round back button (left) and the swipe pill (right); on the first slide the back button keeps its place but is hidden, and on the last the swipe pill is hidden. Stage padding is 80u at the sides and 56u at top and bottom, or the device safe-area inset when that is larger.

Headlines and figures are centred; lists, rank tables, grids and the title card are left-set and stretch to the stage width. Spacing follows the system steps (8, 16, 24, 40, 64, 96 in canvas px times `--u`); 32u is the internal step for cards and table rows.

Charts sit in the stage on container units: the 24-hour chart is 13cqh tall with 2px gaps, the 12-month chart 28cqh with 1.6cqw gaps. Both stand on a 2px ink-muted baseline; bars take the slide tone, the peak is ink, and the quietest month is an outline in the tone.

**The PNG Canvas.** The summary card is drawn with Canvas 2D at 1080x1920 and the poster slide shows that exact canvas at 56cqh tall. Content sits between y = 250 and y = 1670 (safe-story), inside an 80px side margin. Order: centred topic pill, media card (470px tall), two-column grid with a 64px gutter and 48px row gap, the persona across the full width, then the credit centred near the bottom. safe-story applies to the PNG only; story slides use the stage padding above.

## Elevation & Depth

Depth comes from light, not stacking. The ground is flat; auras glow behind it, grain sits on top, and only things that float over an aura get a shadow.

### Shadow Vocabulary
- **Card lift** (`box-shadow: 0 24px 60px rgba(0,0,0,.45)`): the chat-title card, the poster preview, the framed desktop story, and the poster's media card (drawn with the same blur and offset on canvas).
- **Number glow** (`text-shadow: 0 0 28u` at 40% of the text's own colour): figures and the cover name. A soft halo, never neon.

### Named Rules
**The Lift Over Light Rule.** Only a card floating over an aura or ground gets card lift. Pills, buttons, rows and charts are flat.

**The Grain Always Rule.** Film grain covers every slide (SVG fractal noise, 22% overlay) and the PNG (seeded 256px noise tile, 22% overlay). Never remove it; it is what makes the colour read as print.

**The Edge Light Rule.** One aura per slide, at the edges, chosen by slide type: arcs for the cover, late night and persona; flow for statements and numbers; prism for lists and months; halo for a quiet figure. The summary slide has none; its colour comes from the media card. Blur is 48u, softened bands use 48/2.4 (arcs) and 48/1.6 (flow); never let a band's edge turn hard. Text never sits on the bright part of an aura.

## Shapes

Soft and round at the edges, sharp only where art is concerned. Pills and buttons are full pills (999px); cards use the large radius (44u on the story, 44px on the PNG); the poster preview and the framed story use the medium radius (28u / 28px). The list art squares are deliberately sharp (0). Bars in charts get a 2-3px top radius only. Rank tables are drawn with 2px hairline rules, and a CSS triangle marks each row.

## Components

### Buttons
- **Round button** (back): a glass circle, 88u with a 44px floor, holding a stroke arrow (24-unit SVG, stroke 3.5, round caps and joins, ink).
- **Swipe pill** (next): glass pill with the label ("Geser", or "Ketuk untuk mulai" on the cover) followed by a round arrow cap.
- **CTA**: ink pill with on-accent text, 96u tall with a 48px floor, 32u label at a 16px floor, 700 weight. One primary per screen ("Simpan gambar").
- **Ghost CTA**: the same pill in glass with ink text, for the secondary action (share). It appears only when the browser can share files.
- **Hover / Active**: lift 2px on hover, sink 1px on press, 200ms on the standard ease. Disabled CTAs drop to 55% opacity and show the saving label.
- **Focus**: a 3px ink outline offset 3px on every control.

### Chips
- **Topic pill**: glass, label type, three-bar equalizer mark, the masthead in bold and the slide name at 80% after a middle dot. Left on story slides, centred on the PNG.
- **Count pill**: glass, `n/total` in tabular label type, right of the top row; hidden from assistive tech (the live status line announces the page instead).
- **Estimate badge**: a small glass pill reading "estimasi" / "estimate", set beside every estimated unit.

### Cards / Containers
- **Chat-title card**: ground-raised, 44u radius, card lift, 32u by 40u padding; a muted caption label over the title in bold body. Story only.
- **Two-column grid**: figures in the slide tone over muted captions, 40u row gap and 64u gutter.

### Inputs / Fields
- **Anonymous toggle**: a 48x28px pill switch in glass with a 20px ink knob; on, the track turns lime and the knob on-accent. Its label row keeps a 44px target. Shown only when a name exists.

### Navigation
- Tap the right two thirds or swipe left to go forward, the left third or swipe right to go back. Arrow keys, Page Up/Down, Space, Home and End do the same. The new slide pushes the old one out horizontally (620ms, cubic-bezier(.65,0,.2,1)), then its aura lights up from 25% to full and from 1.08 scale (1400ms after a 200ms delay, on the standard ease).

### Rank List
Up to five rows: a centred index in the display face, a sharp art square (136u) filled with a blurred aura gradient (five fixed variants), then the item title and a muted count. The whole list takes the slide tone.

### Rank Table
Rows between 2px hairline rules, each with index, title, count and a triangle marker, all in the slide tone. The first row is the active one: ink text and an ink bottom rule, nothing added under its title.

### Summary Card (PNG)
The SummaryCard recipe drawn on canvas: centred topic pill, a ground-raised media card with card lift filled by four glow blobs (violet, moss-to-lime, ice-to-lavender, ember) as radial gradients, shaded to ground at the bottom, carrying the name in display 104px (fits down to 48px) over a 42px lead line. Below, the grid: muted 28px labels over coral values (72px figures, 52px words, or a numbered top-three list at 36px), then the persona, then the credit. The toggle swaps the name for the generic "you".

### Named Rules
**The Glass Edge Rule.** Every small element at the slide edge (topic pill, count, back, swipe, estimate badge) sits on glass, so it reads over any part of an aura.

**The Repeat, Don't Reveal Rule.** The summary card repeats numbers the story already showed; it never introduces new data, and it never shows a chat title.

**The Portable Canvas Rule.** The PNG is drawn with plain Canvas 2D so it renders the same in every browser: glow blobs are radial gradients, not `ctx.filter` blur (unsupported in Safari), and grain is a fixed-seed noise tile, so the same data always yields the same image.

## Do's and Don'ts

### Do:
- **Do** start every slide on ground (#141414) with grain over it and one aura from the slide-type table.
- **Do** pick one text tone per slide: lavender to open and reflect, lime for statements and numbers, coral for lists and the summary.
- **Do** write every size as canvas px times `--u`, and give small text its floor (15px body, 13px caption, 12px label) and every control a 44px target.
- **Do** label every estimated number: a glass "estimasi" / "estimate" badge on the slide, and "(estimasi)" in the cell label on the PNG.
- **Do** keep chat titles to the story's title card; the PNG shows only counts, topics, words, the persona and the name (or "you" when the toggle is on).
- **Do** honour reduced motion: with `prefers-reduced-motion` or `#still` in the URL, slides cut without the push and the aura shows without lighting up; under `prefers-reduced-motion` the hover and toggle transitions are removed too.
- **Do** draw poster light with radial gradients and grain with the seeded noise tile.

### Don't:
- **Don't** colour text, rules or controls with the aura colours.
- **Don't** put white or ink text on a light fill; use on-accent.
- **Don't** set small text directly on an aura; it goes on a glass pill.
- **Don't** add drop shadows to pills, buttons, rows or charts; card lift is only for floating cards (the quiet-month bar's inset outline is a stroke, not elevation).
- **Don't** add an icon set; the only marks are the three-bar equalizer, the stroke arrow and the table triangle.
- **Don't** set uppercase tracked labels or eyebrows; the only all-caps text is the OBROLAN name.
- **Don't** put a chat title, or anything from message text, on the PNG.
- **Don't** show any display name but OBROLAN, and never "Wrapped"; the package name ai-wrapped appears only in the PNG credit line.
