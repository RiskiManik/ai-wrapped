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

<!-- impeccable:design-map -->
Name: OBROLAN
Colors: primary: lavender #a7a2f7; primary: lime #c8ee7c; primary: coral #f4a48f; tertiary (aura only): aura-violet #5a3ee0, aura-moss #5f8f2e, aura-ember #e5553f, aura-ice #a6ecf0; neutral: ground #141414; neutral: ground-raised #222225; neutral: glass rgba(46,46,58,.78); neutral: ink #f5f2ea; neutral: ink-muted #a9a59d; neutral: on-accent #141414; neutral: hairline rgba(244,164,143,.55)
Fonts: Unbounded (mega-number, stat-number, headline-xl, headline, title); Plus Jakarta Sans (lead, body, caption, label)
Spacing: space-1 8px, space-2 16px, space-3 24px, space-4 40px, space-5 64px, space-6 96px, safe-edge 80px, stage-y 56px (all x --u on the story), safe-story 250px (PNG only)
Radius: none 0, md 28px, lg 44px, pill 999px
North Star: "The Lit Recap"
Rules:
- The One Tone Rule. Each slide sets one text tone (lavender, lime or coral). The statement or stat block (lead-in, figure, unit, note, lead and sub lines), list titles and items take that tone; the closing narrative line, card text and pill text are ink; captions, meta and grid labels are ink-muted. Never mix two accent tones in the text of one slide.
- The Aura Is Not Ink Rule. aura-violet, aura-moss, aura-ember and aura-ice are only for light: auras, glow blobs and art squares. They never colour text, rules or controls.
- The Dark Text On Light Rule. Anything set on a light fill (the ink CTA, the lime toggle) uses on-accent, never white.
- (+10 more)
Elevation:
- Card lift: 0 24px 60px rgba(0,0,0,.45)
- Number glow: text-shadow 0 0 28u at 40% of the text colour
Don't:
- Don't colour text, rules or controls with the aura colours.
- Don't put white or ink text on a light fill; use on-accent.
- Don't set small text directly on an aura; it goes on a glass pill.
- Don't add drop shadows to pills, buttons, rows or charts; card lift is only for floating cards (the quiet-month bar's inset outline is a stroke, not elevation).
- Don't add an icon set; the only marks are the three-bar equalizer, the stroke arrow and the table triangle.
- Don't set uppercase tracked labels or eyebrows; the only all-caps text is the OBROLAN name.
- Don't put a chat title, or anything from message text, on the PNG.
- Don't show any display name but OBROLAN, and never "Wrapped"; the package name ai-wrapped appears only in the PNG credit line.
Map: skills/ai-wrapped/assets/i18n/id.json
Full: .impeccable/design-full.md (read a section when you need its detail)
