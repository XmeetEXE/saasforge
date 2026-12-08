# Colour theory for SaaS film — deep reference

*Part of `docs/deep/`. Companion to `docs/03-colour-art-direction.md`. All palettes are
generic starting points computed in HSL; brand colour always wins over theory.*

## One accent is an identity system

The single-accent rule is not minimalism for its own sake. In a 24-second film the
viewer gets perhaps three colour memories: the world (white canvas or dark void), the
accent (identity + protagonist + keyword + CTA), and one semantic event (success green
or alarm red). Every additional hue spends from that budget. Two accents do not make a
film twice as branded; they make it unbranded, because the eye cannot decide which
colour means 'the product'.

Accent jobs, in priority order: protagonist object, keyword in headline, primary UI
action, selection/focus states, logo. If the accent appears somewhere that is none of
these, it is decoration and should be removed or greyed.

## Semantic colour is a contract

Green = success/money/done. Red = alarm/decline/danger. Amber = warning/pending.
These meanings are borrowed from the viewer's whole life; spending them decoratively
(green headline because it looks fresh) breaks the contract and the proof beat later
has no colour left to pay with. Success colour appears only at real success, in the
same frame the state becomes true — early green is lying UI.

A warm colour used once in a cool film is a story event: the single pink insult, the
one amber warning, the red decline isolated in a mono world. Scarcity is what makes it
read. Use the alarm colour twice and it is a theme; once and it is a plot point.

## Colour as state change (the saturation arc)

Chaos is saturated, order is calm. Pile-up beats run high saturation, mixed hues,
competing accents; resolution desaturates 30–50%, aligns to one accent, opens negative
space. Arriving headline words are tinted accent and settle to ink — colour literally
shows reading order. The arc can be measured: sample average saturation per second;
premium films show a clear downward slope from hook to lockup with one semantic spike
at proof.

## Two worlds

**White canvas.** Premium paper, never flat: soft sheen gradient (white → 2–4% grey or
accent tint), subtle shadows, restrained glow under key elements. Ink is near-black
tinted toward the accent hue (e.g. hsl(accent, 25%, 8%)) rather than pure #000, which
vibrates against white and looks unstyled.

**Dark void.** Near-black tinted toward accent (hsl(accent, 40%, 4–7%)), radial
floor-glow or aurora in accent at low opacity, UI panels lighter than background with
1 px rim light. Pure black #000 kills depth cues and banding appears in gradients;
tinted near-black keeps the world branded and gradable.

Dark/light alternation every 6–15 s at narrative turns; hard cut reserved for world
flips, shock, final black. Within a world, transitions morph.

## Light, glass, glow

One light direction per film (top-left key → bottom-right deep). Shadows fall
consistently; glow pools beneath key elements in accent at 15–35% opacity, blurred
40–90 px. Glass = translucent fill (white 6–12% on dark, ink 3–6% on light) + 1 px
rim (white 18–28% top edge) + restrained bloom. Glass everywhere is fog; glass on the
hero element only is material.

## Contrast is legibility law

Essential text ≥4.5:1 against its background (WCAG AA), large display type ≥3:1.
Accent on white frequently fails for small text — use accent for keywords/large type
and ink for body, or darken accent 10–15% lightness for text duty. Tables below compute
contrast for every hue at working lightness values so choices are made with numbers.

## Colour-vision deficiency

Roughly 1 in 12 men has red-green deficiency. Semantic states must differ by icon,
label and position, never colour alone: tick + 'Paid' + green, not green alone.
Red/green chart lines need direct labels or dash patterns. Blue/orange is the safest
opposing pair; red/green the riskiest.

## Hue wheel reference (every 10°): accent candidates and contrast

| Hue | Accent L55 | Text-safe L42 | Glow L68 | L55 on white | L42 on white | L55 on near-black | Temperature |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0° | #EE2B2B | #C61010 | #F76464 | 4.2:1 | 6.0:1 | 4.7:1 | warm |
| 10° | #EE4B2B | #C62E10 | #F77C64 | 3.7:1 | 5.5:1 | 5.3:1 | warm |
| 20° | #EE6C2B | #C64D10 | #F79564 | 3.1:1 | 4.7:1 | 6.4:1 | warm |
| 30° | #EE8C2B | #C66B10 | #F7AD64 | 2.5:1 | 3.8:1 | 7.9:1 | warm |
| 40° | #EEAD2B | #C68910 | #F7C664 | 2.0:1 | 3.0:1 | 10.0:1 | warm |
| 50° | #EECD2B | #C6A810 | #F7DE64 | 1.6:1 | 2.3:1 | 12.6:1 | warm |
| 60° | #EEEE2B | #C6C610 | #F7F764 | 1.2:1 | 1.8:1 | 15.9:1 | warm |
| 70° | #CDEE2B | #A8C610 | #DEF764 | 1.3:1 | 2.0:1 | 14.9:1 | transitional |
| 80° | #ADEE2B | #89C610 | #C6F764 | 1.4:1 | 2.1:1 | 14.2:1 | transitional |
| 90° | #8CEE2B | #6BC610 | #ADF764 | 1.5:1 | 2.2:1 | 13.5:1 | transitional |
| 100° | #6CEE2B | #4DC610 | #95F764 | 1.5:1 | 2.2:1 | 13.1:1 | transitional |
| 110° | #4BEE2B | #2EC610 | #7CF764 | 1.5:1 | 2.3:1 | 12.8:1 | transitional |
| 120° | #2BEE2B | #10C610 | #64F764 | 1.6:1 | 2.3:1 | 12.6:1 | transitional |
| 130° | #2BEE4B | #10C62E | #64F77C | 1.6:1 | 2.3:1 | 12.6:1 | transitional |
| 140° | #2BEE6C | #10C64D | #64F795 | 1.5:1 | 2.3:1 | 12.8:1 | transitional |
| 150° | #2BEE8C | #10C66B | #64F7AD | 1.5:1 | 2.3:1 | 12.9:1 | transitional |
| 160° | #2BEEAD | #10C689 | #64F7C6 | 1.5:1 | 2.2:1 | 13.1:1 | transitional |
| 170° | #2BEECD | #10C6A8 | #64F7DE | 1.5:1 | 2.2:1 | 13.4:1 | cool |
| 180° | #2BEEEE | #10C6C6 | #64F7F7 | 1.4:1 | 2.1:1 | 13.7:1 | cool |
| 190° | #2BCDEE | #10A8C6 | #64DEF7 | 1.9:1 | 2.8:1 | 10.4:1 | cool |
| 200° | #2BADEE | #1089C6 | #64C6F7 | 2.5:1 | 3.9:1 | 7.8:1 | cool |
| 210° | #2B8CEE | #106BC6 | #64ADF7 | 3.4:1 | 5.3:1 | 5.7:1 | cool |
| 220° | #2B6CEE | #104DC6 | #6495F7 | 4.7:1 | 7.2:1 | 4.2:1 | cool |
| 230° | #2B4BEE | #102EC6 | #647CF7 | 6.3:1 | 9.4:1 | 3.1:1 | cool |
| 240° | #2B2BEE | #1010C6 | #6464F7 | 7.8:1 | 11.0:1 | 2.5:1 | cool |
| 250° | #4B2BEE | #2E10C6 | #7C64F7 | 7.3:1 | 10.5:1 | 2.7:1 | cool |
| 260° | #6C2BEE | #4D10C6 | #9564F7 | 6.5:1 | 9.5:1 | 3.0:1 | cool |
| 270° | #8C2BEE | #6B10C6 | #AD64F7 | 5.7:1 | 8.4:1 | 3.5:1 | cool |
| 280° | #AD2BEE | #8910C6 | #C664F7 | 4.8:1 | 7.1:1 | 4.1:1 | cool |
| 290° | #CD2BEE | #A810C6 | #DE64F7 | 4.1:1 | 5.9:1 | 4.9:1 | cool |
| 300° | #EE2BEE | #C610C6 | #F764F7 | 3.4:1 | 4.9:1 | 5.8:1 | transitional |
| 310° | #EE2BCD | #C610A8 | #F764DE | 3.6:1 | 5.2:1 | 5.5:1 | transitional |
| 320° | #EE2BAD | #C61089 | #F764C6 | 3.8:1 | 5.5:1 | 5.3:1 | transitional |
| 330° | #EE2B8C | #C6106B | #F764AD | 3.9:1 | 5.7:1 | 5.0:1 | transitional |
| 340° | #EE2B6C | #C6104D | #F76495 | 4.0:1 | 5.9:1 | 4.9:1 | warm |
| 350° | #EE2B4B | #C6102E | #F7647C | 4.1:1 | 6.0:1 | 4.8:1 | warm |

## Lightness ladders for hero hues

### Blue (hue 222°)

| Lightness | Hex | On white | On near-black | Role |
| --- | --- | --- | --- | --- |
| L5 | #020917 | 19.9:1 | 1.0:1 | bg void |
| L10 | #05112E | 18.6:1 | 1.1:1 | bg void |
| L15 | #071A46 | 16.9:1 | 1.2:1 | panel |
| L20 | #09225D | 15.0:1 | 1.3:1 | panel |
| L25 | #0B2B74 | 13.0:1 | 1.5:1 | accent dark |
| L30 | #0E338B | 11.3:1 | 1.8:1 | accent dark |
| L35 | #103CA2 | 9.6:1 | 2.1:1 | accent dark |
| L40 | #1245BA | 8.1:1 | 2.4:1 | accent dark |
| L45 | #154DD1 | 7.0:1 | 2.8:1 | accent |
| L50 | #1756E8 | 5.9:1 | 3.3:1 | accent |
| L55 | #2E67EA | 4.9:1 | 4.0:1 | accent |
| L60 | #4578ED | 4.1:1 | 4.9:1 | accent |
| L65 | #5D88EF | 3.4:1 | 5.9:1 | tint/glow |
| L70 | #7499F1 | 2.8:1 | 7.1:1 | tint/glow |
| L75 | #8BAAF4 | 2.3:1 | 8.6:1 | tint/glow |
| L80 | #A2BBF6 | 1.9:1 | 10.3:1 | tint/glow |
| L85 | #B9CCF8 | 1.6:1 | 12.3:1 | paper tint |
| L90 | #D1DDFA | 1.4:1 | 14.5:1 | paper tint |
| L95 | #E8EEFD | 1.2:1 | 17.0:1 | paper tint |

### Violet (hue 262°)

| Lightness | Hex | On white | On near-black | Role |
| --- | --- | --- | --- | --- |
| L5 | #0A0217 | 20.3:1 | 1.0:1 | bg void |
| L10 | #14052E | 19.3:1 | 1.0:1 | bg void |
| L15 | #1E0746 | 17.9:1 | 1.1:1 | panel |
| L20 | #28095D | 16.3:1 | 1.2:1 | panel |
| L25 | #320B74 | 14.6:1 | 1.4:1 | accent dark |
| L30 | #3C0E8B | 12.9:1 | 1.5:1 | accent dark |
| L35 | #4610A2 | 11.3:1 | 1.7:1 | accent dark |
| L40 | #5012BA | 9.8:1 | 2.0:1 | accent dark |
| L45 | #5A15D1 | 8.5:1 | 2.3:1 | accent |
| L50 | #6417E8 | 7.4:1 | 2.7:1 | accent |
| L55 | #732EEA | 6.3:1 | 3.1:1 | accent |
| L60 | #8345ED | 5.2:1 | 3.8:1 | accent |
| L65 | #925DEF | 4.2:1 | 4.7:1 | tint/glow |
| L70 | #A274F1 | 3.3:1 | 5.9:1 | tint/glow |
| L75 | #B18BF4 | 2.7:1 | 7.4:1 | tint/glow |
| L80 | #C1A2F6 | 2.2:1 | 9.2:1 | tint/glow |
| L85 | #D0B9F8 | 1.8:1 | 11.3:1 | paper tint |
| L90 | #E0D1FA | 1.4:1 | 13.8:1 | paper tint |
| L95 | #EFE8FD | 1.2:1 | 16.6:1 | paper tint |

### Emerald (hue 158°)

| Lightness | Hex | On white | On near-black | Role |
| --- | --- | --- | --- | --- |
| L5 | #021710 | 18.5:1 | 1.1:1 | bg void |
| L10 | #052E1F | 14.8:1 | 1.3:1 | bg void |
| L15 | #07462F | 10.9:1 | 1.8:1 | panel |
| L20 | #095D3E | 7.9:1 | 2.5:1 | panel |
| L25 | #0B744E | 5.8:1 | 3.4:1 | accent dark |
| L30 | #0E8B5D | 4.3:1 | 4.6:1 | accent dark |
| L35 | #10A26D | 3.3:1 | 6.0:1 | accent dark |
| L40 | #12BA7C | 2.5:1 | 7.8:1 | accent dark |
| L45 | #15D18C | 2.0:1 | 9.9:1 | accent |
| L50 | #17E89B | 1.6:1 | 12.3:1 | accent |
| L55 | #2EEAA5 | 1.6:1 | 12.6:1 | accent |
| L60 | #45EDAF | 1.5:1 | 13.2:1 | accent |
| L65 | #5DEFB9 | 1.4:1 | 13.7:1 | tint/glow |
| L70 | #74F1C3 | 1.4:1 | 14.2:1 | tint/glow |
| L75 | #8BF4CD | 1.3:1 | 15.0:1 | tint/glow |
| L80 | #A2F6D7 | 1.3:1 | 15.7:1 | tint/glow |
| L85 | #B9F8E1 | 1.2:1 | 16.5:1 | paper tint |
| L90 | #D1FAEB | 1.1:1 | 17.5:1 | paper tint |
| L95 | #E8FDF5 | 1.1:1 | 18.6:1 | paper tint |

### Orange (hue 24°)

| Lightness | Hex | On white | On near-black | Role |
| --- | --- | --- | --- | --- |
| L5 | #170B02 | 19.4:1 | 1.0:1 | bg void |
| L10 | #2E1505 | 17.1:1 | 1.2:1 | bg void |
| L15 | #462007 | 14.3:1 | 1.4:1 | panel |
| L20 | #5D2B09 | 11.6:1 | 1.7:1 | panel |
| L25 | #74350B | 9.3:1 | 2.1:1 | accent dark |
| L30 | #8B400E | 7.4:1 | 2.7:1 | accent dark |
| L35 | #A24B10 | 5.9:1 | 3.3:1 | accent dark |
| L40 | #BA5512 | 4.8:1 | 4.1:1 | accent dark |
| L45 | #D16015 | 3.9:1 | 5.1:1 | accent |
| L50 | #E86B17 | 3.2:1 | 6.2:1 | accent |
| L55 | #EA792E | 2.9:1 | 6.8:1 | accent |
| L60 | #ED8845 | 2.6:1 | 7.7:1 | accent |
| L65 | #EF975D | 2.3:1 | 8.7:1 | tint/glow |
| L70 | #F1A674 | 2.0:1 | 9.8:1 | tint/glow |
| L75 | #F4B58B | 1.8:1 | 11.1:1 | tint/glow |
| L80 | #F6C4A2 | 1.6:1 | 12.5:1 | tint/glow |
| L85 | #F8D2B9 | 1.4:1 | 14.0:1 | paper tint |
| L90 | #FAE1D1 | 1.3:1 | 15.8:1 | paper tint |
| L95 | #FDF0E8 | 1.1:1 | 17.7:1 | paper tint |

### Red (hue 4°)

| Lightness | Hex | On white | On near-black | Role |
| --- | --- | --- | --- | --- |
| L5 | #170402 | 19.9:1 | 1.0:1 | bg void |
| L10 | #2E0705 | 18.3:1 | 1.1:1 | bg void |
| L15 | #460B07 | 16.0:1 | 1.2:1 | panel |
| L20 | #5D0F09 | 13.7:1 | 1.4:1 | panel |
| L25 | #74120B | 11.5:1 | 1.7:1 | accent dark |
| L30 | #8B160E | 9.5:1 | 2.1:1 | accent dark |
| L35 | #A21A10 | 7.8:1 | 2.5:1 | accent dark |
| L40 | #BA1E12 | 6.4:1 | 3.1:1 | accent dark |
| L45 | #D12115 | 5.3:1 | 3.7:1 | accent |
| L50 | #E82517 | 4.5:1 | 4.4:1 | accent |
| L55 | #EA3B2E | 4.1:1 | 4.9:1 | accent |
| L60 | #ED5145 | 3.6:1 | 5.5:1 | accent |
| L65 | #EF665D | 3.1:1 | 6.3:1 | tint/glow |
| L70 | #F17C74 | 2.7:1 | 7.4:1 | tint/glow |
| L75 | #F4928B | 2.3:1 | 8.8:1 | tint/glow |
| L80 | #F6A8A2 | 1.9:1 | 10.4:1 | tint/glow |
| L85 | #F8BEB9 | 1.6:1 | 12.3:1 | paper tint |
| L90 | #FAD3D1 | 1.4:1 | 14.4:1 | paper tint |
| L95 | #FDE9E8 | 1.2:1 | 16.9:1 | paper tint |

### Cyan (hue 192°)

| Lightness | Hex | On white | On near-black | Role |
| --- | --- | --- | --- | --- |
| L5 | #021317 | 19.0:1 | 1.0:1 | bg void |
| L10 | #05262E | 15.9:1 | 1.2:1 | bg void |
| L15 | #073946 | 12.5:1 | 1.6:1 | panel |
| L20 | #094C5D | 9.5:1 | 2.1:1 | panel |
| L25 | #0B5F74 | 7.2:1 | 2.7:1 | accent dark |
| L30 | #0E728B | 5.5:1 | 3.6:1 | accent dark |
| L35 | #1085A2 | 4.3:1 | 4.6:1 | accent dark |
| L40 | #1298BA | 3.4:1 | 5.9:1 | accent dark |
| L45 | #15ABD1 | 2.7:1 | 7.3:1 | accent |
| L50 | #17BEE8 | 2.2:1 | 9.0:1 | accent |
| L55 | #2EC5EA | 2.0:1 | 9.7:1 | accent |
| L60 | #45CBED | 1.9:1 | 10.4:1 | accent |
| L65 | #5DD2EF | 1.8:1 | 11.2:1 | tint/glow |
| L70 | #74D8F1 | 1.6:1 | 12.1:1 | tint/glow |
| L75 | #8BDFF4 | 1.5:1 | 13.1:1 | tint/glow |
| L80 | #A2E5F6 | 1.4:1 | 14.2:1 | tint/glow |
| L85 | #B9ECF8 | 1.3:1 | 15.4:1 | paper tint |
| L90 | #D1F2FA | 1.2:1 | 16.7:1 | paper tint |
| L95 | #E8F9FD | 1.1:1 | 18.3:1 | paper tint |

### Amber (hue 38°)

| Lightness | Hex | On white | On near-black | Role |
| --- | --- | --- | --- | --- |
| L5 | #171002 | 18.9:1 | 1.0:1 | bg void |
| L10 | #2E1F05 | 16.0:1 | 1.2:1 | bg void |
| L15 | #462F07 | 12.6:1 | 1.6:1 | panel |
| L20 | #5D3E09 | 9.7:1 | 2.0:1 | panel |
| L25 | #744E0B | 7.4:1 | 2.7:1 | accent dark |
| L30 | #8B5D0E | 5.7:1 | 3.5:1 | accent dark |
| L35 | #A26D10 | 4.4:1 | 4.5:1 | accent dark |
| L40 | #BA7C12 | 3.5:1 | 5.6:1 | accent dark |
| L45 | #D18C15 | 2.8:1 | 7.0:1 | accent |
| L50 | #E89B17 | 2.3:1 | 8.6:1 | accent |
| L55 | #EAA52E | 2.1:1 | 9.3:1 | accent |
| L60 | #EDAF45 | 1.9:1 | 10.2:1 | accent |
| L65 | #EFB95D | 1.8:1 | 11.1:1 | tint/glow |
| L70 | #F1C374 | 1.6:1 | 12.0:1 | tint/glow |
| L75 | #F4CD8B | 1.5:1 | 13.1:1 | tint/glow |
| L80 | #F6D7A2 | 1.4:1 | 14.3:1 | tint/glow |
| L85 | #F8E1B9 | 1.3:1 | 15.5:1 | paper tint |
| L90 | #FAEBD1 | 1.2:1 | 16.8:1 | paper tint |
| L95 | #FDF5E8 | 1.1:1 | 18.3:1 | paper tint |

### Pink (hue 332°)

| Lightness | Hex | On white | On near-black | Role |
| --- | --- | --- | --- | --- |
| L5 | #17020C | 20.0:1 | 1.0:1 | bg void |
| L10 | #2E0518 | 18.2:1 | 1.1:1 | bg void |
| L15 | #460724 | 16.0:1 | 1.2:1 | panel |
| L20 | #5D0930 | 13.6:1 | 1.5:1 | panel |
| L25 | #740B3C | 11.3:1 | 1.7:1 | accent dark |
| L30 | #8B0E48 | 9.3:1 | 2.1:1 | accent dark |
| L35 | #A21054 | 7.7:1 | 2.6:1 | accent dark |
| L40 | #BA1260 | 6.3:1 | 3.1:1 | accent dark |
| L45 | #D1156C | 5.2:1 | 3.8:1 | accent |
| L50 | #E81779 | 4.3:1 | 4.5:1 | accent |
| L55 | #EA2E86 | 4.0:1 | 4.9:1 | accent |
| L60 | #ED4593 | 3.6:1 | 5.5:1 | accent |
| L65 | #EF5DA1 | 3.1:1 | 6.4:1 | tint/glow |
| L70 | #F174AE | 2.7:1 | 7.4:1 | tint/glow |
| L75 | #F48BBC | 2.3:1 | 8.7:1 | tint/glow |
| L80 | #F6A2C9 | 1.9:1 | 10.3:1 | tint/glow |
| L85 | #F8B9D7 | 1.6:1 | 12.2:1 | paper tint |
| L90 | #FAD1E4 | 1.4:1 | 14.4:1 | paper tint |
| L95 | #FDE8F2 | 1.2:1 | 16.9:1 | paper tint |

## Harmony systems around an accent

Harmonies are for the rare second colour (semantic or single-use warm event), not for building rainbow systems. In one-accent films the complement is usually the alarm/warm event colour.

| Accent hue | Complement | Analogous | Triadic | Split-complementary |
| --- | --- | --- | --- | --- |
| 0° | 180° complement | 30° / 330° analogous | 120° / 240° triadic | 150° / 210° split-comp |
| 15° | 195° complement | 45° / 345° analogous | 135° / 255° triadic | 165° / 225° split-comp |
| 30° | 210° complement | 60° / 0° analogous | 150° / 270° triadic | 180° / 240° split-comp |
| 45° | 225° complement | 75° / 15° analogous | 165° / 285° triadic | 195° / 255° split-comp |
| 60° | 240° complement | 90° / 30° analogous | 180° / 300° triadic | 210° / 270° split-comp |
| 75° | 255° complement | 105° / 45° analogous | 195° / 315° triadic | 225° / 285° split-comp |
| 90° | 270° complement | 120° / 60° analogous | 210° / 330° triadic | 240° / 300° split-comp |
| 105° | 285° complement | 135° / 75° analogous | 225° / 345° triadic | 255° / 315° split-comp |
| 120° | 300° complement | 150° / 90° analogous | 240° / 0° triadic | 270° / 330° split-comp |
| 135° | 315° complement | 165° / 105° analogous | 255° / 15° triadic | 285° / 345° split-comp |
| 150° | 330° complement | 180° / 120° analogous | 270° / 30° triadic | 300° / 0° split-comp |
| 165° | 345° complement | 195° / 135° analogous | 285° / 45° triadic | 315° / 15° split-comp |
| 180° | 0° complement | 210° / 150° analogous | 300° / 60° triadic | 330° / 30° split-comp |
| 195° | 15° complement | 225° / 165° analogous | 315° / 75° triadic | 345° / 45° split-comp |
| 210° | 30° complement | 240° / 180° analogous | 330° / 90° triadic | 0° / 60° split-comp |
| 225° | 45° complement | 255° / 195° analogous | 345° / 105° triadic | 15° / 75° split-comp |
| 240° | 60° complement | 270° / 210° analogous | 0° / 120° triadic | 30° / 90° split-comp |
| 255° | 75° complement | 285° / 225° analogous | 15° / 135° triadic | 45° / 105° split-comp |
| 270° | 90° complement | 300° / 240° analogous | 30° / 150° triadic | 60° / 120° split-comp |
| 285° | 105° complement | 315° / 255° analogous | 45° / 165° triadic | 75° / 135° split-comp |
| 300° | 120° complement | 330° / 270° analogous | 60° / 180° triadic | 90° / 150° split-comp |
| 315° | 135° complement | 345° / 285° analogous | 75° / 195° triadic | 105° / 165° split-comp |
| 330° | 150° complement | 0° / 300° analogous | 90° / 210° triadic | 120° / 180° split-comp |
| 345° | 165° complement | 15° / 315° analogous | 105° / 225° triadic | 135° / 195° split-comp |

## Semantic palette starting points

| Role | HSL | Hex | On white | On near-black | Rule |
| --- | --- | --- | --- | --- | --- |
| Success | hsl(152,72%,42%) | #1EB870 | 2.6:1 | 7.7:1 | Only at real success |
| Success bright (dark world) | hsl(152,80%,58%) | #3EEA9A | 1.6:1 | 12.6:1 | Glow/tick on void |
| Alarm | hsl(4,84%,52%) | #EB2B1E | 4.3:1 | 4.6:1 | Once per film ideally |
| Warning | hsl(38,95%,50%) | #F9A006 | 2.1:1 | 9.5:1 | Pending/caution only |
| Info/accent blue | hsl(222,85%,55%) | #2B65EE | 5.0:1 | 4.0:1 | Identity, not decoration |
| Neutral ink | hsl(222,25%,10%) | #131720 | 17.9:1 | 1.1:1 | Tinted toward accent |
| Neutral paper | hsl(222,20%,97%) | #F6F7F9 | 1.1:1 | 18.4:1 | Never flat pure white |
| Void | hsl(262,45%,6%) | #0D0816 | 19.7:1 | 1.0:1 | Tinted near-black |

## Gradient construction

Two-stop gradients band; three stops with a mid tone 8–12% lightness between ends grade smoothly. Direction follows light (top-left → bottom-right). Accent gradients shift hue ±12° across stops for richness (blue → violet) rather than only lightness. Add 2–4% grain over large gradients to hide banding after compression.

| Base hue | Stop 0% | Stop 50% | Stop 100% | CSS (2-stop shorthand) |
| --- | --- | --- | --- | --- |
| 0° | #F04C4C | #EC3E13 | #B84F0A | linear-gradient(135deg, #F04C4C, #B84F0A) |
| 30° | #F09E4C | #ECAB13 | #B8A70A | linear-gradient(135deg, #F09E4C, #B8A70A) |
| 60° | #F0F04C | #C1EC13 | #72B80A | linear-gradient(135deg, #F0F04C, #72B80A) |
| 90° | #9EF04C | #54EC13 | #1BB80A | linear-gradient(135deg, #9EF04C, #1BB80A) |
| 120° | #4CF04C | #13EC3E | #0AB84F | linear-gradient(135deg, #4CF04C, #0AB84F) |
| 150° | #4CF09E | #13ECAB | #0AB8A7 | linear-gradient(135deg, #4CF09E, #0AB8A7) |
| 180° | #4CF0F0 | #13C1EC | #0A72B8 | linear-gradient(135deg, #4CF0F0, #0A72B8) |
| 210° | #4C9EF0 | #1354EC | #0A1BB8 | linear-gradient(135deg, #4C9EF0, #0A1BB8) |
| 240° | #4C4CF0 | #3E13EC | #4F0AB8 | linear-gradient(135deg, #4C4CF0, #4F0AB8) |
| 270° | #9E4CF0 | #AB13EC | #A70AB8 | linear-gradient(135deg, #9E4CF0, #A70AB8) |
| 300° | #F04CF0 | #EC13C1 | #B80A72 | linear-gradient(135deg, #F04CF0, #B80A72) |
| 330° | #F04C9E | #EC1354 | #B80A1B | linear-gradient(135deg, #F04C9E, #B80A1B) |

## Saturation arc planning

| Beat | Saturation target | Direction |
| --- | --- | --- |
| Hook chaos | ~85% avg saturation | Mixed hues, competing |
| Pain peak | ~90% avg saturation | Alarm/warm event lands |
| Product entry | ~65% avg saturation | Accent asserts, others grey |
| Demo | ~50% avg saturation | UI neutrals, accent actions |
| Proof | ~55% avg saturation | Semantic spike only |
| Payoff | ~40% avg saturation | Calm, space, small type |
| Lockup | ~45% avg saturation | Accent + ink/void only |

## Mistakes

| Mistake | Why | Fix |
| --- | --- | --- |
| Two accents | Identity splits, eye cannot rank | One accent; second colour semantic/single-use only |
| Pure #000 / #FFF worlds | Vibration, banding, unstyled | Tinted near-black / paper with sheen |
| Green before success | Semantic contract broken | Colour arrives with true state |
| Accent small text on white | Contrast fail, illegible keyword | Darken 10–15% L for text duty; check tables |
| Rainbow integrations orbit | Breadth reads as chaos | Grey/glyph chips, accent centre (rights permitting) |
| Glow everywhere | Fog, no hierarchy | Glow under hero element only |


## Appendix — Complete one-accent palette systems by hue

Each system: tinted void, paper, ink, accent, text-safe accent, glow, and the complementary single-use warm/alarm candidate. Contrast computed WCAG.

### Accent hue 0°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #160808 | 18.1:1 | — | Background, tinted near-black |
| Paper (light world) | #F9F5F5 | — | 18.1:1 | Background, soft sheen |
| Ink | #211212 | 16.7:1 | 1.1:1 | Body/headline on paper |
| Accent | #EE2B2B | 3.9:1 | 4.7:1 | Protagonist, keyword, CTA |
| Accent text-safe | #BD0F0F | 6.0:1 | 3.0:1 | Small accent text on paper |
| Glow/tint | #F76464 | 2.8:1 | 6.5:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #2BEEEE | 1.3:1 | 13.6:1 | Warm event / alarm candidate, once |

### Accent hue 15°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #160C08 | 17.9:1 | — | Background, tinted near-black |
| Paper (light world) | #F9F6F5 | — | 17.9:1 | Background, soft sheen |
| Ink | #211612 | 16.4:1 | 1.1:1 | Body/headline on paper |
| Accent | #EE5B2B | 3.2:1 | 5.7:1 | Protagonist, keyword, CTA |
| Accent text-safe | #BD3B0F | 5.1:1 | 3.5:1 | Small accent text on paper |
| Glow/tint | #F78964 | 2.2:1 | 8.0:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #2BBDEE | 2.0:1 | 8.8:1 | Warm event / alarm candidate, once |

### Accent hue 30°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #160F08 | 17.8:1 | — | Background, tinted near-black |
| Paper (light world) | #F9F7F5 | — | 17.8:1 | Background, soft sheen |
| Ink | #211A12 | 16.1:1 | 1.1:1 | Body/headline on paper |
| Accent | #EE8C2B | 2.3:1 | 7.6:1 | Protagonist, keyword, CTA |
| Accent text-safe | #BD660F | 3.9:1 | 4.6:1 | Small accent text on paper |
| Glow/tint | #F7AD64 | 1.8:1 | 10.1:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #2B8CEE | 3.2:1 | 5.5:1 | Warm event / alarm candidate, once |

### Accent hue 45°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #161308 | 17.5:1 | — | Background, tinted near-black |
| Paper (light world) | #F9F8F5 | — | 17.5:1 | Background, soft sheen |
| Ink | #211D12 | 15.8:1 | 1.1:1 | Body/headline on paper |
| Accent | #EEBD2B | 1.7:1 | 10.6:1 | Protagonist, keyword, CTA |
| Accent text-safe | #BD910F | 2.7:1 | 6.4:1 | Small accent text on paper |
| Glow/tint | #F7D264 | 1.4:1 | 12.7:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #2B5BEE | 5.2:1 | 3.4:1 | Warm event / alarm candidate, once |

### Accent hue 60°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #161608 | 17.3:1 | — | Background, tinted near-black |
| Paper (light world) | #F9F9F5 | — | 17.3:1 | Background, soft sheen |
| Ink | #212112 | 15.4:1 | 1.1:1 | Body/headline on paper |
| Accent | #EEEE2B | 1.2:1 | 14.7:1 | Protagonist, keyword, CTA |
| Accent text-safe | #BDBD0F | 1.9:1 | 9.1:1 | Small accent text on paper |
| Glow/tint | #F7F764 | 1.1:1 | 16.0:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #2B2BEE | 7.4:1 | 2.3:1 | Warm event / alarm candidate, once |

### Accent hue 75°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #131608 | 17.3:1 | — | Background, tinted near-black |
| Paper (light world) | #F8F9F5 | — | 17.3:1 | Background, soft sheen |
| Ink | #1D2112 | 15.5:1 | 1.1:1 | Body/headline on paper |
| Accent | #BDEE2B | 1.3:1 | 13.5:1 | Protagonist, keyword, CTA |
| Accent text-safe | #91BD0F | 2.1:1 | 8.3:1 | Small accent text on paper |
| Glow/tint | #D2F764 | 1.2:1 | 15.0:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #5B2BEE | 6.6:1 | 2.6:1 | Warm event / alarm candidate, once |

### Accent hue 90°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #0F1608 | 17.4:1 | — | Background, tinted near-black |
| Paper (light world) | #F7F9F5 | — | 17.4:1 | Background, soft sheen |
| Ink | #1A2112 | 15.6:1 | 1.1:1 | Body/headline on paper |
| Accent | #8CEE2B | 1.4:1 | 12.6:1 | Protagonist, keyword, CTA |
| Accent text-safe | #66BD0F | 2.2:1 | 7.8:1 | Small accent text on paper |
| Glow/tint | #ADF764 | 1.2:1 | 14.3:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #8C2BEE | 5.4:1 | 3.2:1 | Warm event / alarm candidate, once |

### Accent hue 105°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #0C1608 | 17.5:1 | — | Background, tinted near-black |
| Paper (light world) | #F6F9F5 | — | 17.5:1 | Background, soft sheen |
| Ink | #162112 | 15.7:1 | 1.1:1 | Body/headline on paper |
| Accent | #5BEE2B | 1.4:1 | 12.1:1 | Protagonist, keyword, CTA |
| Accent text-safe | #3BBD0F | 2.3:1 | 7.5:1 | Small accent text on paper |
| Glow/tint | #89F764 | 1.3:1 | 13.7:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #BD2BEE | 4.2:1 | 4.2:1 | Warm event / alarm candidate, once |

### Accent hue 120°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #081608 | 17.5:1 | — | Background, tinted near-black |
| Paper (light world) | #F5F9F5 | — | 17.5:1 | Background, soft sheen |
| Ink | #122112 | 15.8:1 | 1.1:1 | Body/headline on paper |
| Accent | #2BEE2B | 1.5:1 | 11.8:1 | Protagonist, keyword, CTA |
| Accent text-safe | #0FBD0F | 2.4:1 | 7.4:1 | Small accent text on paper |
| Glow/tint | #64F764 | 1.3:1 | 13.3:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #EE2BEE | 3.2:1 | 5.5:1 | Warm event / alarm candidate, once |

### Accent hue 135°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #08160C | 17.5:1 | — | Background, tinted near-black |
| Paper (light world) | #F5F9F6 | — | 17.5:1 | Background, soft sheen |
| Ink | #122116 | 15.7:1 | 1.1:1 | Body/headline on paper |
| Accent | #2BEE5B | 1.5:1 | 11.9:1 | Protagonist, keyword, CTA |
| Accent text-safe | #0FBD3B | 2.4:1 | 7.4:1 | Small accent text on paper |
| Glow/tint | #64F789 | 1.3:1 | 13.5:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #EE2BBD | 3.5:1 | 5.1:1 | Warm event / alarm candidate, once |

### Accent hue 150°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #08160F | 17.5:1 | — | Background, tinted near-black |
| Paper (light world) | #F5F9F7 | — | 17.5:1 | Background, soft sheen |
| Ink | #12211A | 15.7:1 | 1.1:1 | Body/headline on paper |
| Accent | #2BEE8C | 1.4:1 | 12.1:1 | Protagonist, keyword, CTA |
| Accent text-safe | #0FBD66 | 2.3:1 | 7.5:1 | Small accent text on paper |
| Glow/tint | #64F7AD | 1.3:1 | 13.6:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #EE2B8C | 3.7:1 | 4.7:1 | Warm event / alarm candidate, once |

### Accent hue 165°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #081613 | 17.4:1 | — | Background, tinted near-black |
| Paper (light world) | #F5F9F8 | — | 17.4:1 | Background, soft sheen |
| Ink | #12211D | 15.7:1 | 1.1:1 | Body/headline on paper |
| Accent | #2BEEBD | 1.4:1 | 12.4:1 | Protagonist, keyword, CTA |
| Accent text-safe | #0FBD91 | 2.3:1 | 7.7:1 | Small accent text on paper |
| Glow/tint | #64F7D2 | 1.3:1 | 13.9:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #EE2B5B | 3.9:1 | 4.5:1 | Warm event / alarm candidate, once |

### Accent hue 180°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #081616 | 17.4:1 | — | Background, tinted near-black |
| Paper (light world) | #F5F9F9 | — | 17.4:1 | Background, soft sheen |
| Ink | #122121 | 15.6:1 | 1.1:1 | Body/headline on paper |
| Accent | #2BEEEE | 1.4:1 | 12.8:1 | Protagonist, keyword, CTA |
| Accent text-safe | #0FBDBD | 2.2:1 | 7.9:1 | Small accent text on paper |
| Glow/tint | #64F7F7 | 1.2:1 | 14.2:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #EE2B2B | 3.9:1 | 4.4:1 | Warm event / alarm candidate, once |

### Accent hue 195°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #081316 | 17.6:1 | — | Background, tinted near-black |
| Paper (light world) | #F5F8F9 | — | 17.6:1 | Background, soft sheen |
| Ink | #121D21 | 16.1:1 | 1.1:1 | Body/headline on paper |
| Accent | #2BBDEE | 2.0:1 | 8.6:1 | Protagonist, keyword, CTA |
| Accent text-safe | #0F91BD | 3.4:1 | 5.2:1 | Small accent text on paper |
| Glow/tint | #64D2F7 | 1.6:1 | 10.9:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #EE5B2B | 3.2:1 | 5.5:1 | Warm event / alarm candidate, once |

### Accent hue 210°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #080F16 | 17.9:1 | — | Background, tinted near-black |
| Paper (light world) | #F5F7F9 | — | 17.9:1 | Background, soft sheen |
| Ink | #121A21 | 16.4:1 | 1.1:1 | Body/headline on paper |
| Accent | #2B8CEE | 3.2:1 | 5.6:1 | Protagonist, keyword, CTA |
| Accent text-safe | #0F66BD | 5.3:1 | 3.4:1 | Small accent text on paper |
| Glow/tint | #64ADF7 | 2.2:1 | 8.1:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #EE8C2B | 2.3:1 | 7.7:1 | Warm event / alarm candidate, once |

### Accent hue 225°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #080C16 | 18.1:1 | — | Background, tinted near-black |
| Paper (light world) | #F5F6F9 | — | 18.1:1 | Background, soft sheen |
| Ink | #121621 | 16.7:1 | 1.1:1 | Body/headline on paper |
| Accent | #2B5BEE | 5.1:1 | 3.6:1 | Protagonist, keyword, CTA |
| Accent text-safe | #0F3BBD | 8.2:1 | 2.2:1 | Small accent text on paper |
| Glow/tint | #6489F7 | 3.0:1 | 6.0:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #EEBD2B | 1.6:1 | 11.1:1 | Warm event / alarm candidate, once |

### Accent hue 240°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #080816 | 18.3:1 | — | Background, tinted near-black |
| Paper (light world) | #F5F5F9 | — | 18.3:1 | Background, soft sheen |
| Ink | #121221 | 17.0:1 | 1.1:1 | Body/headline on paper |
| Accent | #2B2BEE | 7.2:1 | 2.5:1 | Protagonist, keyword, CTA |
| Accent text-safe | #0F0FBD | 10.6:1 | 1.7:1 | Small accent text on paper |
| Glow/tint | #6464F7 | 4.1:1 | 4.5:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #EEEE2B | 1.1:1 | 16.0:1 | Warm event / alarm candidate, once |

### Accent hue 255°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #0C0816 | 18.2:1 | — | Background, tinted near-black |
| Paper (light world) | #F6F5F9 | — | 18.2:1 | Background, soft sheen |
| Ink | #161221 | 16.9:1 | 1.1:1 | Body/headline on paper |
| Accent | #5B2BEE | 6.4:1 | 2.8:1 | Protagonist, keyword, CTA |
| Accent text-safe | #3B0FBD | 9.7:1 | 1.9:1 | Small accent text on paper |
| Glow/tint | #8964F7 | 3.7:1 | 4.9:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #BDEE2B | 1.3:1 | 14.5:1 | Warm event / alarm candidate, once |

### Accent hue 270°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #0F0816 | 18.2:1 | — | Background, tinted near-black |
| Paper (light world) | #F7F5F9 | — | 18.2:1 | Background, soft sheen |
| Ink | #1A1221 | 16.8:1 | 1.1:1 | Body/headline on paper |
| Accent | #8C2BEE | 5.2:1 | 3.5:1 | Protagonist, keyword, CTA |
| Accent text-safe | #660FBD | 8.2:1 | 2.2:1 | Small accent text on paper |
| Glow/tint | #AD64F7 | 3.3:1 | 5.6:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #8CEE2B | 1.3:1 | 13.5:1 | Warm event / alarm candidate, once |

### Accent hue 285°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #130816 | 18.1:1 | — | Background, tinted near-black |
| Paper (light world) | #F8F5F9 | — | 18.1:1 | Background, soft sheen |
| Ink | #1D1221 | 16.7:1 | 1.1:1 | Body/headline on paper |
| Accent | #BD2BEE | 4.1:1 | 4.4:1 | Protagonist, keyword, CTA |
| Accent text-safe | #910FBD | 6.5:1 | 2.8:1 | Small accent text on paper |
| Glow/tint | #D264F7 | 2.8:1 | 6.4:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #5BEE2B | 1.4:1 | 12.8:1 | Warm event / alarm candidate, once |

### Accent hue 300°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #160816 | 18.0:1 | — | Background, tinted near-black |
| Paper (light world) | #F9F5F9 | — | 18.0:1 | Background, soft sheen |
| Ink | #211221 | 16.6:1 | 1.1:1 | Body/headline on paper |
| Accent | #EE2BEE | 3.1:1 | 5.8:1 | Protagonist, keyword, CTA |
| Accent text-safe | #BD0FBD | 4.9:1 | 3.7:1 | Small accent text on paper |
| Glow/tint | #F764F7 | 2.4:1 | 7.5:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #2BEE2B | 1.5:1 | 12.4:1 | Warm event / alarm candidate, once |

### Accent hue 315°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #160813 | 18.0:1 | — | Background, tinted near-black |
| Paper (light world) | #F9F5F8 | — | 18.0:1 | Background, soft sheen |
| Ink | #21121D | 16.6:1 | 1.1:1 | Body/headline on paper |
| Accent | #EE2BBD | 3.4:1 | 5.3:1 | Protagonist, keyword, CTA |
| Accent text-safe | #BD0F91 | 5.3:1 | 3.4:1 | Small accent text on paper |
| Glow/tint | #F764D2 | 2.5:1 | 7.1:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #2BEE5B | 1.4:1 | 12.5:1 | Warm event / alarm candidate, once |

### Accent hue 330°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #16080F | 18.1:1 | — | Background, tinted near-black |
| Paper (light world) | #F9F5F7 | — | 18.1:1 | Background, soft sheen |
| Ink | #21121A | 16.7:1 | 1.1:1 | Body/headline on paper |
| Accent | #EE2B8C | 3.6:1 | 5.0:1 | Protagonist, keyword, CTA |
| Accent text-safe | #BD0F66 | 5.7:1 | 3.2:1 | Small accent text on paper |
| Glow/tint | #F764AD | 2.6:1 | 6.9:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #2BEE8C | 1.4:1 | 12.7:1 | Warm event / alarm candidate, once |

### Accent hue 345°

| Role | Hex | Contrast on paper | Contrast on void | Use |
| --- | --- | --- | --- | --- |
| Void (dark world) | #16080C | 18.1:1 | — | Background, tinted near-black |
| Paper (light world) | #F9F5F6 | — | 18.1:1 | Background, soft sheen |
| Ink | #211216 | 16.7:1 | 1.1:1 | Body/headline on paper |
| Accent | #EE2B5B | 3.8:1 | 4.8:1 | Protagonist, keyword, CTA |
| Accent text-safe | #BD0F3B | 5.9:1 | 3.1:1 | Small accent text on paper |
| Glow/tint | #F76489 | 2.7:1 | 6.6:1 | Glow pools, arriving-word tint |
| Complement (single-use) | #2BEEBD | 1.4:1 | 13.1:1 | Warm event / alarm candidate, once |
