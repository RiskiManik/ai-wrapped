---
name: OBROLAN
description: A year with AI, published as one year-end special issue of a pop magazine, ending in a pull-out poster.
colors:
  paper: "#fdfdfc"
  ink: "#17131a"
  process-magenta: "#ff2e97"
  process-yellow: "#ffe100"
  process-cyan: "#00b4f0"
  newsstand-dark: "#2a2430"
typography:
  display:
    fontFamily: "Bagel Fat One, Arial Rounded MT Bold, Arial Black, system-ui, sans-serif"
    fontSize: "34cqw"
    fontWeight: 400
    lineHeight: 0.92
    letterSpacing: "-0.005em"
  masthead:
    fontFamily: "Bagel Fat One, Arial Rounded MT Bold, Arial Black, system-ui, sans-serif"
    fontSize: "22cqw"
    fontWeight: 400
    lineHeight: 0.86
  headline:
    fontFamily: "Bricolage Grotesque Variable, ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "9.4cqw"
    fontWeight: 800
    lineHeight: 0.98
    letterSpacing: "-0.02em"
    fontVariation: "'wdth' 78"
  title:
    fontFamily: "Bricolage Grotesque Variable, ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "7.6cqw"
    fontWeight: 800
    lineHeight: 1.02
    fontVariation: "'wdth' 80"
  lead:
    fontFamily: "Bricolage Grotesque Variable, ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "max(18px, 5.6cqw)"
    fontWeight: 700
    lineHeight: 1.1
    fontVariation: "'wdth' 85"
  body:
    fontFamily: "Bricolage Grotesque Variable, ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "max(15px, 4.4cqw)"
    fontWeight: 520
    lineHeight: 1.35
  label:
    fontFamily: "Bricolage Grotesque Variable, ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "max(11px, 2.9cqw)"
    fontWeight: 750
    letterSpacing: "0.09em"
    fontVariation: "'wdth' 85"
  data:
    fontFamily: "Bricolage Grotesque Variable, ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "max(12px, 3.4cqw)"
    fontWeight: 700
    fontFeature: "'tnum' 1"
rounded:
  none: "0"
  issue: "4px"
  pill: "999px"
  round: "50%"
spacing:
  page-x: "6cqw"
  page-top: "3.6cqh"
  page-bottom: "2.4cqh"
  block: "2.6cqh"
  group: "1.8cqh"
  chart-row: "2.4cqh"
components:
  nav-button:
    backgroundColor: "transparent"
    textColor: "currentColor"
    rounded: "{rounded.round}"
    size: "clamp(44px, 11cqw, 56px)"
  button-primary:
    backgroundColor: "{colors.process-yellow}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    height: "48px"
    padding: "0 5.4cqw"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.paper}"
    rounded: "{rounded.pill}"
    height: "48px"
    padding: "0 5.4cqw"
  toggle-on:
    backgroundColor: "{colors.process-magenta}"
    rounded: "{rounded.pill}"
  slip:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "1.4cqh 3.6cqw 1.6cqh"
  stamp:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0.5cqh 2cqw 0.6cqh"
---

# Design System: OBROLAN

<!-- impeccable:design-map -->
Name: OBROLAN
Colors: primary: process-magenta #ff2e97; secondary: process-yellow #ffe100; tertiary: process-cyan #00b4f0; neutral: paper #fdfdfc; neutral: ink #17131a; neutral: newsstand-dark #2a2430
Fonts: Bagel Fat One (display, masthead); Bricolage Grotesque Variable (headline, title, lead, body, label, data)
Spacing: page-x 6cqw, page-top 3.6cqh, page-bottom 2.4cqh, block 2.6cqh, group 1.8cqh, chart-row 2.4cqh
Radius: none 0, issue 4px, pill 999px, round 50%
North Star: "The Year-End Special Issue"
Rules:
- The Field Rotation Rule. Each page takes one field, and the field sets two plate colours that are never the field itself: paper (plates cyan, magenta), magenta (cyan, yellow), yellow (cyan, magenta), cyan (magenta, yellow), ink (magenta, cyan, type in paper).
- The Ink-Only Type Rule. Running text is always Key Ink, or Paper on an ink field.
- (+6 more)
Elevation:
- Pasted slip: 0 1px 2px rgb(0 0 0/.18), 0 14px 26px -14px rgb(0 0 0/.45)
- Issue on the stand: 0 2px 4px rgb(0 0 0/.3), 0 40px 90px -30px rgb(0 0 0/.7)
- Poster pull-out: 0 2px 4px rgb(0 0 0/.4), 0 26px 40px -18px rgb(0 0 0/.8)
Don't:
- Don't use dark grain, blurred neon blobs, glows, or a lone giant number centred on a dark screen; an ink field still carries left-set type, plates and halftone.
- Don't introduce hues, tinted fills or gradient colour fills beyond paper, ink and the three process colours; gradients appear only as masks that fade halftone dots, and secondary text is de-emphasised only as ink or paper at 0.7–0.75 opacity.
- Don't blur the plate shadows or set them to grey or black; plates are hard and drawn from the palette, never the field colour itself.
- Don't add uppercase tracked kickers or eyebrows above headlines; tracked uppercase belongs only to the running head, slip caption, stamp and poster cell labels.
- Don't round page fields, bars, slips or bands; radius is only for nav circles, pills and the framed desktop issue.
- Don't set running text in a process colour.
- Don't add an icon set; the only icons are the two SVG arrows in the nav buttons.
Map: skills/ai-wrapped/assets/i18n/id.json
Full: .impeccable/design-full.md (read a section when you need its detail)
