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

## Overview

**Creative North Star: "The Year-End Special Issue"**

The recap is printed, not rendered. Every screen is a page of one glossy pop-magazine special: white stock, three process inks laid down as full-bleed page fields, black ink type, and the small imperfections of a cheap four-colour press. Display type sits slightly out of register, tone is made of halftone dots, highlights are die-cut starburst stickers, and the user's chat titles arrive as paper clippings pasted onto the page. The reader flips departments in a strict folio order and ends on a pull-out poster.

Density is magazine density: one dominant figure per page, set big and left, with its facts and labels close by in a condensed grotesque. Everything is sized in container units against a 390:844 issue frame, so a page is a page whether it is a phone screen or a framed page on a desktop newsstand. The voice is warm and a little cheeky; the visual system supplies the cheek through ink, stickers and scale, not through decoration.

It rejects the category default for year-in-review recaps: dark grain, blurred neon blobs, and one giant centred number floating alone on a black screen.

**Key Characteristics:**
- Paper, ink and three process colours; no other hues, no tinted fills, no gradients as colour.
- Misregistered display type: two offset colour plates under every Bagel Fat One line.
- Halftone dots as the only tone; starburst stickers as the only highlight shape.
- Running head, folio and round nav buttons on every page, in fixed positions.
- Tabular numbers with their labels set directly against the data.
- The story and the PNG poster share one palette, one plate system and one folio sequence.

## Colors

Process printing on white stock: one paper, one key ink, and cyan, magenta, yellow as flat page fields and plate colours.

### Primary
- **Process Magenta** (process-magenta): the issue's signature ink. Masthead fill, the busiest bar or hour (the peak), the toggle's on state, and a full page field for departments that need the loudest volume (topics, quiz persona).

### Secondary
- **Process Yellow** (process-yellow): the cover-star band, the primary action on the poster page, sticker fill on magenta, bar fill on magenta fields, and a page field (teaser, longest chat, months).

### Tertiary
- **Process Cyan** (process-cyan): the cover's bonus sticker, the second cover-line number, the poster's quiz band, and a page field (first chat, projects, words).

### Neutral
- **Paper** (paper): page stock, slip background, ghost button stroke and text on ink fields, the "quietest month" bar (paper with an ink outline).
- **Key Ink** (ink): all body type, rules, bars, ranks; also a full page field for the late-night page and the poster spread.
- **Newsstand Dark** (newsstand-dark): only the desktop surround behind the framed 390:844 issue. Never used inside a page.

### Named Rules
**The Field Rotation Rule.** Each page takes one field, and the field sets two plate colours that are never the field itself: paper (plates cyan, magenta), magenta (cyan, yellow), yellow (cyan, magenta), cyan (magenta, yellow), ink (magenta, cyan, type in paper). The shipped order is paper cover, cyan, yellow, paper, magenta, cyan, yellow, ink, paper, yellow, cyan, magenta, ink poster. Two adjacent pages never share a field. With every page present the shipped order honours this, but the rotation is static: when optional pages drop out, same-field pages can meet (longest and months both yellow, minutes and rhythm both paper, projects and words both cyan, topics and persona both magenta). The test for any page set: after filtering, no two consecutive pages share a field.

**The Ink-Only Type Rule.** Running text is always Key Ink, or Paper on an ink field. Process colours carry display figures, bars and fields, never paragraphs. The one exception is the poster page's one-line error note, set in yellow on ink so a failed save reads as a warning.

## Typography

**Display Font:** Bagel Fat One (with Arial Rounded MT Bold, Arial Black, system-ui)
**Body Font:** Bricolage Grotesque Variable, weight 200–800, width 75–100 (with ui-sans-serif, system-ui, Segoe UI, Roboto)

Both load as woff2 from `cdn.jsdelivr.net/npm/@fontsource…@5.3.0` with `font-display: swap`; the page must read correctly on the fallback stacks when the CDN fails.

**Character:** A fat, bouncy, rounded display face for the masthead and the one big figure per page, against a variable grotesque that is squeezed narrow and heavy for headlines and labels and opened back up to normal width for reading text. The width axis does the job a second family would.

### Hierarchy
- **Masthead** (Bagel 400, 22cqw, 0.86): OBROLAN on the cover, fitted to the column; also the bold word in the running head at 1.15em of the label size.
- **Display** (Bagel 400, 34–36cqw, 0.92; up to 62–78cqw for a single short figure such as a day number or message count; the day number is also capped at 32cqh so short screens keep the body line clear of the nav): the cover star (the user's name), the page's hero figure, the persona title. Always misregistered.
- **Headline** (Bricolage 800, width 78%, 9.4cqw, 0.98, -0.02em, balanced wrap): department headlines on chart pages.
- **Title** (Bricolage 800, width 80%, 7.6cqw, 1.02): chart row labels; the first row grows to 14cqw.
- **Lead** (Bricolage 700, width 85%, max(18px, 5.6cqw), 1.1): the short line that introduces a hero figure.
- **Body** (Bricolage 520, max(15px, 4.4cqw), 1.35, max 32ch, pretty wrap): narrative lines.
- **Label** (Bricolage 750, width 85%, max(11px, 2.9cqw), 0.09em, uppercase): running head, slip caption, stamp. Uppercase tracking is reserved for these three.
- **Data** (Bricolage 700, max(12px, 3.4cqw), tabular): bar counts, axis ticks, folio, superscript word counts.

### Named Rules
**The Fit, Don't Wrap Rule.** Display lines are set at their full container size and then shrunk (in 6% steps, floor 12px) until they fit their column in a set number of lines: one for figures and the masthead, two for the cover star, three for the persona. Display type never truncates and never breaks mid-word.

**The Straight Quotes Rule.** The user's own typed words always sit in straight double quotes ("kopi"), in condensed 750 weight, so they read as quoted speech apart from the editorial voice. Labels from data (topics, projects) are not quoted.

**The Tabular Rule.** Every number is tabular (`tnum`) and locale-formatted through `Intl` (15.624 in Indonesian, 15,624 in English). Dates, times, weekdays and months come from `Intl.DateTimeFormat` in the page language, never from hard-coded strings.

## Layout

The page is a 390:844 container (`container-type: size`) and every measurement inside it is in `cqw`/`cqh`, with `px` floors only on reading sizes and hit targets. On phones the issue fills the viewport (`100dvh`); at aspect ratios of 3:4 and wider it becomes a framed page, `min(100dvh - 40px, 920px)` tall, centred on Newsstand Dark.

Each page is a column: running head at the top, a body that pushes its groups apart (`space-between`), and the folio bar at the bottom. Page padding is 3.6cqh top, 6cqw sides, 2.4cqh bottom, each yielding to the safe-area inset when larger. Body groups are separated by 2.6cqh, items inside a group by 1.8cqh, chart rows by 2.4cqh. Full-bleed bands (the cover star, poster bands) break out of the side padding with negative margins rather than sitting inside a card.

Composition is left-set: hero figures, headlines and lists start at the left margin; stickers and halftone fields live on the right and top-right, rotated off the grid.

**The One Figure Rule.** A page carries one dominant display figure or headline, never two competing ones. Supporting numbers go into a facts list or cover lines at Title/Data scale.

### Poster (1080×1920 Canvas)
The poster is the issue's fast version, drawn with Canvas 2D at 1080×1920 with a 72px margin, and the page shows that exact canvas. Top to bottom: an ink running strip (104px) with the issue name in paper and the year in yellow; the masthead fitted to width (up to 320px); the strap; a full-width yellow cover-star band (300px) with a magenta halftone rising to the right and the name (or "you" in anonymous mode); two big Bagel numbers on one shared size and baseline (minutes with its "(estimate)" line, chats with active days); a two-column index of up to eight department cells, each labelled `folio · department` in tracked uppercase over a condensed 800 value, separated by ink rules; a cyan quiz band (250px) with ink halftone, the persona title and a yellow starburst sticker pointing to the quiz page; a footer line with the masthead, a made-locally credit and the poster's own folio. Chat titles never appear on the poster.

## Elevation & Depth

The page is flat print. Depth inside a page comes from overprinting: misregistered plates behind type, halftone fields behind figures, stickers rotated on top. Real shadows exist only where a physical object sits on another surface.

### Shadow Vocabulary
- **Pasted slip** (`box-shadow: 0 1px 2px rgb(0 0 0/.18), 0 14px 26px -14px rgb(0 0 0/.45)`): a chat-title clipping lifting slightly off the page.
- **Issue on the stand** (`box-shadow: 0 2px 4px rgb(0 0 0/.3), 0 40px 90px -30px rgb(0 0 0/.7)`): the framed issue on desktop only.
- **Poster pull-out** (`box-shadow: 0 2px 4px rgb(0 0 0/.4), 0 26px 40px -18px rgb(0 0 0/.8)`, with a 2px dashed paper outline at 9px offset as the perforation): the poster preview on the ink page.

### Named Rules
**The Misregistration Rule.** Every Bagel Fat One line except the running-head masthead and sticker text carries the plate shadow: `text-shadow: calc(var(--mis)*-1) 0 0 var(--pa), var(--mis) calc(var(--mis)*.6) 0 var(--pb)`, with `--mis` a registered length property resting at 3px. The plates are hard (zero blur), opposite in direction, and always the two plate colours of the current field. A display line may override its plates locally (the masthead uses cyan and yellow under magenta; the teaser's question mark uses cyan and paper) but never drops them. The Canvas poster mirrors this with three opaque `fillText` passes (plate A at −off, plate B at +off/+0.6·off, key colour on top) at 6–9px offsets.

**The Halftone Rule.** Tone is dots, never a gradient fill: a radial-gradient dot at 30% of a 7–9px cell, faded in and out with a linear mask so the dots thin to nothing. On the canvas the dot radius itself is graded across the band on an offset grid (18–22px cells). Dots appear in plate or ink colour, never as grey.

## Shapes

Square by default: page fields, bands, bars, slips and stamps have no radius. Roundness is reserved for things the hand touches: the round nav buttons (50%), the pill buttons and toggle (999px), and the 4px corner on the framed desktop issue. Stickers are 16-point starbursts (18 on the poster) with an inner radius of 0.8, rotated between −8° and +10°. Slips rotate −1.5°, the estimate stamp −6°.

## Components

### Navigation
- **Character:** a printed page furniture strip, not an app bar.
- **Running head:** masthead word in Bagel plus the year on the left, the department name (or the cover's folio) on the right, Label style, over a 2px rule in the current text colour.
- **Folio bar:** a round prev button, the folio (`hal. 05 / 13`, tabular, with the total in 500 weight), and a round next button. On the cover the folio is replaced by the tap hint; the prev button is hidden on the first page and next on the last.
- **Nav button:** 11cqw circle (44px minimum, 56px maximum), 2px stroke in the current text colour, transparent, a 2.6-stroke SVG arrow. Hover fills with the text colour and inverts the arrow. Focus is a 3px current-colour outline at 3px offset, used everywhere.
- **Input:** tap the left third to go back and the rest to go forward, swipe horizontally (40px, more horizontal than vertical), or use →/←, PageDown/PageUp, Space, Home, End.

### Buttons
- **Shape:** full pill (999px), 48px tall, 5.4cqw side padding, Bricolage 800 at width 85%.
- **Primary:** yellow fill and stroke with ink text (Save poster).
- **Ghost:** transparent with a 2px paper stroke and paper text (Share; shown only when the device can share files).
- **Hover / Active:** lifts 2px on hover, presses 1px on active, over 200ms on the issue easing. Disabled drops to 55% opacity with a progress cursor while saving.

### Toggle
- **Style:** pill track 11cqw by 6.2cqw (44 by 26px minimum) with a 2px paper stroke and a paper knob; on state fills the track magenta. Labelled "anonymous" and shown only when a name exists.

### Slip (signature)
A chat title cut out and pasted on: paper background, ink text, rotated −1.5°, the pasted-slip shadow, a tracked uppercase caption ("Chat title") at 70% opacity over the title in Bricolage 700 at max(16px, 4.8cqw), breaking anywhere. Slips appear only in the HTML story, never on the poster, and are omitted in anonymous builds.

### Starburst sticker (signature)
A polygon starburst in a plate colour with Bagel text in ink, rotated off the grid and absolutely placed (cover top-right, persona top-right) or set in flow (longest chat's word count). Decorative stickers are `aria-hidden`; a sticker that carries data stays readable. Stickers point to other pages by folio ("Bonus poster! p. 13").

### Estimate stamp
Ink block with paper Label text, rotated −6°, set inline after any estimated figure. Every estimated number carries it (or "(estimate)" on the poster).

### Charts (signature)
- **Ranked bars (topics, projects):** each row is a Bagel rank numeral (11cqw, misregistered; 19cqw for #1), then a Title-style label, then a bar whose length is the share of the top count across the width left after a 26cqw reserve. The count sits directly at the bar's tip in Data style, so the number reads as part of the bar. Row #1 is larger and its bar is filled with ink halftone dots. Bars are ink on paper, yellow on magenta, paper on cyan.
- **Hours:** 24 ink columns 2px apart on a 2px baseline, 14cqh tall; the favourite hour is magenta and carries its time as a tag directly above it. Five axis ticks below (0, 6, 12, 18, 23).
- **Months:** 12 ink columns on a 2px baseline, 30cqh tall; the busiest is magenta, the quietest is paper outlined in ink, and only those two carry their count above the column. Narrow month initials sit under every column.
- **Facts list:** 2px top rule, 1.5px rule under each row; a right-aligned tabular figure (800, width 80%, 6.6cqw) beside its sentence.

### Cover
Masthead across the top, strap with sources, a full-bleed yellow star band with a magenta halftone rising to the right, the issue line, the user's name as cover star, a cyan "Bonus poster" sticker, and a two-by-two grid of cover lines (two big misregistered figures, the top topic, and a teaser pointing to the quiz page by folio).

### Motion
- **Page turn:** a push. The new page slides in from the side of travel while the old one slides out, 620ms `cubic-bezier(.65,0,.2,1)`.
- **Ink settle:** as the page lands, `--mis` animates from 14px (22px on first load) down to 3px over 900ms after a 120ms delay with an overshooting `cubic-bezier(.2,1.4,.4,1)`, so the plates snap into near-register.
- **Controls:** 200ms colour and lift transitions on `cubic-bezier(.16,1,.3,1)`.
- **Reduced motion:** under `prefers-reduced-motion: reduce` (or the `#still` hash used for screenshots) the turn is a hard cut, the settle does not run, and control transitions are off. Plates stay at their 3px rest.

### Language and folio
Every UI string comes from `skills/ai-wrapped/assets/i18n/id.json` and `en.json`, Indonesian by default; plurals go through `Intl.PluralRules`. The folio string is localised ("hal. {n}" / "p. {n}") and is always two-digit padded. Folio numbers are assigned after optional pages drop out, so cross-references on the cover, stickers and poster always point at the page that actually exists.

## Do's and Don'ts

### Do:
- **Do** give every page exactly one field from paper, magenta, yellow, cyan or ink, never the same field as its neighbour, and take its plate colours from the Field Rotation Rule.
- **Do** misregister every Bagel Fat One line with the `--mis` plates, and mirror it with three opaque passes on the canvas.
- **Do** size everything in cqw/cqh against the 390:844 frame, with px floors only on reading sizes (15px body, 11px labels) and 44px hit targets.
- **Do** fit display lines to their column with the fit routine instead of truncating or letting them overflow.
- **Do** put labels directly on their data: counts at the bar tip, the peak hour above its column, folio and department over each poster value.
- **Do** mark every estimated number with the estimate stamp or "(estimate)".
- **Do** keep the running head, folio and nav buttons on every page in the same places.
- **Do** keep chat titles on slips in the story and off the poster.

### Don't:
- **Don't** use dark grain, blurred neon blobs, glows, or a lone giant number centred on a dark screen; an ink field still carries left-set type, plates and halftone.
- **Don't** introduce hues, tinted fills or gradient colour fills beyond paper, ink and the three process colours; gradients appear only as masks that fade halftone dots, and secondary text is de-emphasised only as ink or paper at 0.7–0.75 opacity.
- **Don't** blur the plate shadows or set them to grey or black; plates are hard and drawn from the palette, never the field colour itself.
- **Don't** add uppercase tracked kickers or eyebrows above headlines; tracked uppercase belongs only to the running head, slip caption, stamp and poster cell labels.
- **Don't** round page fields, bars, slips or bands; radius is only for nav circles, pills and the framed desktop issue.
- **Don't** set running text in a process colour.
- **Don't** add an icon set; the only icons are the two SVG arrows in the nav buttons.
