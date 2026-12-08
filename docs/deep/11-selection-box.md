# Deep dive — Selection box set design

*Also called: design-tool frame, bounding box, guides. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

The selection rectangle of design software — outline, corner handles, dimension labels, smart guides — becomes the film's set design. Headlines sit inside selection boxes, cursor drags boxes to resize type, guides snap elements into alignment. The tool's interface is the stage.

## Narrative job

Selection box signals precision, craft and 'made by designers' instantly, and gives cursor narration something physical to manipulate. For design/creative tools it is honest set design; for other products it is a framing device that says 'this detail matters, measured'.

## Use it when

- Design/creative/dev tools where selection is real UI.
- Precision claims: alignment, spacing, measurement shown as guides snapping.
- Ident/brand films needing a distinctive, ownable frame system.

## Avoid it when

- Products with no design-tool relationship — borrowed grammar reads as costume.
- Boxes around everything: selection means 'this one, now'; permanent boxes mean nothing.
- Tiny dimension labels as essential information; they are texture/flavour.

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension label scrambles/types in. |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appear at alignment points. |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished design. |
| **Total (typical)** |  | **1900 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Outline draw | 400–600 ms | 500 ms power2.inOut | Draw direction clockwise from top-left reads as intentional; fade-in outline is a weaker cousin. |
| Handle size | 10–16 px squares, white fill, accent stroke | 12 px | Handles must read at delivery size; below 8 px they are noise. |
| Box lag behind cursor | 60–100 ms | 80 ms | Lag sells physicality: box is dragged, not glued. Same easing, offset start. |
| Guide lines | 1 px accent, 60% opacity, extend full frame | snap flash 150 ms | Guides appear only near alignment (±6 px), flash on snap, fade after. |
| Dimension label | mono 20–28 px, accent pill | updates live during drag | Numbers changing during drag = precision theatre. Values should be plausible for the layout. |
| Box colour | accent only | one accent | Selection blue is a cliché; brand accent makes it ownable. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |
| `back.out(1.4)` | 0% | 38% | 67% | 86% | 99% | 105% | 107% | 106% | 104% | 101% | 100% | 7.1% | 14% | 33% | 4.40× |
| `power2.out` | 0% | 27% | 49% | 66% | 78% | 88% | 94% | 97% | 99% | 100% | 100% | — | 21% | 54% | 3.00× |

## GSAP implementation

```js
// Selection box drag: outline draws, handles pop,
// box lags cursor, guides snap.
function selectionDrag(tl, box, handles, cursor, to, at) {
  tl.fromTo(box, { scaleX: 0.6, scaleY: 0.6, opacity: 0 },
      { scaleX: 1, scaleY: 1, opacity: 1, duration: 0.5,
        ease: "power2.inOut" }, at)
    .fromTo(handles, { scale: 0 },
      { scale: 1, duration: 0.3, ease: "back.out(1.6)",
        stagger: 0.06 }, at + 0.35)
    .to(cursor, { x: to.x, y: to.y, duration: 0.9,
                  ease: "power2.inOut" }, at + 0.8)
    .to(box, { width: to.w, height: to.h, rotation: to.r || 0,
               duration: 0.9, ease: "power2.inOut" }, at + 0.88)
    .fromTo(".guide", { opacity: 0 },
      { opacity: 0.6, duration: 0.15, yoyo: true, repeat: 1 },
      at + 1.62); // snap flash near drag end
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Headline bars in boxes | Each text line boxed; cursor drags bars into alignment, type scales live. | See scenario library (Appendix B) for category fits |
| Blueprint mode | Grid + guides + dimension labels + scramble decode: full technical identity. | See scenario library (Appendix B) for category fits |
| Selection as spotlight | Box isolates one UI element, rest dims; box travels element to element (guided tour). | See scenario library (Appendix B) for category fits |
| Multi-select | Marquee drag selects many items, they group and move as one: bulk action proof. | See scenario library (Appendix B) for category fits |
| Box becomes logo | Selection box shrinks/rotates into logo mark; handles become logo dots. | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Boxes everywhere, always | Selection meaning diluted to decoration. | One selected element at a time; deselect to resolve. |
| No cursor causality | Box resizes by itself; magic, not tool. | Cursor grabs handle, box lags, guides snap. |
| Handles too small | Invisible at phone size; set design lost. | 12 px+ at 1080p, check vertical crop. |
| Dimension labels essential | Tiny numbers carrying real info nobody can read. | Labels are flavour; real numbers get counter treatment. |
| Generic selection blue | Borrowed identity, forgettable. | Brand accent outline/handles/guides. |

## Fictional worked examples

- **Atelier (fictional):** Headline bars boxed on blueprint grid; cursor drags bars, type resizes, guides snap; final lockup deselects into clean logo.
- **Nimbus (fictional, spotlight variant):** Selection box tours task UI: box draws around Today column, travels to streak pill, dims rest. Guided proof.
- **Vaultline (fictional):** Redaction box drags over record fields; dimension label counts fields hidden; box locks with tick.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 500 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Selection box set design as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.13 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.32 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.39 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.90 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 1.03 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 1.22 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 1.29 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 1.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 1.50 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 1.63 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 1.82 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 1.89 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 1.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 2.70 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 2.83 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 3.02 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 3.09 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 2.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 4.32 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 4.45 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 4.64 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 4.71 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 4.57 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 4.80 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 4.93 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 5.12 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 5.19 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 5.05 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 3.30 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 3.43 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 3.62 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 3.69 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 3.55 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 5.52 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 5.65 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 5.84 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 5.91 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 5.77 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Selection box set design

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Selection box set design

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Demo spine: Selection box set design

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Payoff: Selection box set design

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Motif return: Selection box set design

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Task Management — Lockup: Selection box set design

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

### Invoicing — Hook: Selection box set design

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Selection box set design

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `power2.inOut` t→90% | `power3.out` t→90% | `back.out(1.4)` t→90% | `power2.out` t→90% |
| --- | --- | --- | --- | --- |
| 150 ms | 106 ms | 66 ms | 49 ms | 80 ms |
| 300 ms | 212 ms | 131 ms | 98 ms | 161 ms |
| 500 ms | 354 ms | 219 ms | 163 ms | 268 ms |
| 700 ms | 496 ms | 307 ms | 228 ms | 375 ms |
| 1000 ms | 708 ms | 438 ms | 326 ms | 536 ms |
| 1600 ms | 1133 ms | 701 ms | 521 ms | 858 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `power2.inOut` | none | none | 3.00× | 50% | 71% | general use |
| `power3.out` | none | none | 4.00× | 16% | 44% | general use |
| `back.out(1.4)` | 7.06% | none | 4.40× | 14% | 33% | small elements only |
| `power2.out` | none | none | 3.00× | 21% | 54% | general use |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `power2.inOut` (peak-velocity factor 3.00× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 150 ms | 300 ms | 500 ms | 700 ms | 1000 ms | 1600 ms |
| --- | --- | --- | --- | --- | --- | --- |
| 60 px | 400 / 1,199 | 200 / 599 | 120 / 360 | 86 / 257 | 60 / 180 | 38 / 112 |
| 160 px | 1,067 / 3,197 | 533 / 1,598 | 320 / 959 | 229 / 685 | 160 / 480 | 100 / 300 |
| 320 px | 2,133 / 6,394 | 1,067 / 3,197 | 640 / 1,918 | 457 / 1,370 | 320 / 959 | 200 / 599 |
| 560 px | 3,733 / 11,189 | 1,867 / 5,594 | 1,120 / 3,357 | 800 / 2,398 | 560 / 1,678 | 350 / 1,049 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 40 ms stagger | 80 ms stagger | 120 ms stagger | 200 ms stagger |
| --- | --- | --- | --- | --- |
| 2 | 40 ms | 80 ms | 120 ms | 200 ms |
| 3 | 80 ms | 160 ms | 240 ms | 400 ms |
| 4 | 120 ms | 240 ms | 360 ms | 600 ms |
| 5 | 160 ms | 320 ms | 480 ms | 800 ms |
| 6 | 200 ms | 400 ms | 600 ms | 1000 ms |
| 7 | 240 ms | 480 ms | 720 ms | 1200 ms |
| 8 | 280 ms | 560 ms | 840 ms | 1400 ms |
| 9 | 320 ms | 640 ms | 960 ms | 1600 ms |
| 10 | 360 ms | 720 ms | 1080 ms | 1800 ms |
| 11 | 400 ms | 800 ms | 1200 ms | 2000 ms |
| 12 | 440 ms | 880 ms | 1320 ms | 2200 ms |
| 13 | 480 ms | 960 ms | 1440 ms | 2400 ms |
| 14 | 520 ms | 1040 ms | 1560 ms | 2600 ms |
| 15 | 560 ms | 1120 ms | 1680 ms | 2800 ms |
| 16 | 600 ms | 1200 ms | 1800 ms | 3000 ms |
| 17 | 640 ms | 1280 ms | 1920 ms | 3200 ms |
| 18 | 680 ms | 1360 ms | 2040 ms | 3400 ms |
| 19 | 720 ms | 1440 ms | 2160 ms | 3600 ms |
| 20 | 760 ms | 1520 ms | 2280 ms | 3800 ms |
| 21 | 800 ms | 1600 ms | 2400 ms | 4000 ms |
| 22 | 840 ms | 1680 ms | 2520 ms | 4200 ms |
| 23 | 880 ms | 1760 ms | 2640 ms | 4400 ms |
| 24 | 920 ms | 1840 ms | 2760 ms | 4600 ms |
| 25 | 960 ms | 1920 ms | 2880 ms | 4800 ms |
| 26 | 1000 ms | 2000 ms | 3000 ms | 5000 ms |
| 27 | 1040 ms | 2080 ms | 3120 ms | 5200 ms |
| 28 | 1080 ms | 2160 ms | 3240 ms | 5400 ms |
| 29 | 1120 ms | 2240 ms | 3360 ms | 5600 ms |
| 30 | 1160 ms | 2320 ms | 3480 ms | 5800 ms |
| 31 | 1200 ms | 2400 ms | 3600 ms | 6000 ms |
| 32 | 1240 ms | 2480 ms | 3720 ms | 6200 ms |

### C5. Frame conversion for this technique's durations

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 100 ms | 2.4 (2) | 2.5 (2) | 3.0 (3) | 6.0 (6) |
| 150 ms | 3.6 (4) | 3.8 (4) | 4.5 (4) | 9.0 (9) |
| 250 ms | 6.0 (6) | 6.2 (6) | 7.5 (8) | 15.0 (15) |
| 300 ms | 7.2 (7) | 7.5 (8) | 9.0 (9) | 18.0 (18) |
| 400 ms | 9.6 (10) | 10.0 (10) | 12.0 (12) | 24.0 (24) |
| 500 ms | 12.0 (12) | 12.5 (12) | 15.0 (15) | 30.0 (30) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 700 ms | 16.8 (17) | 17.5 (18) | 21.0 (21) | 42.0 (42) |
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |
| 1600 ms | 38.4 (38) | 40.0 (40) | 48.0 (48) | 96.0 (96) |

### C6. Format scaling

Reference Selection box set design: 500 ms / 320 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 500 ms | 320 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 360 ms | 378 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 420 ms | 346 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 400 ms | 358 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 580 ms | 301 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 500 ms Selection box set design beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

| Film length | Beat | Share | Weight | Context |
| --- | --- | --- | --- | --- |
| 6 s | 500 ms | 8.3% of film | supporting beat | 12 such beats would fill the film |
| 10 s | 500 ms | 5.0% of film | punctuation only | 20 such beats would fill the film |
| 15 s | 500 ms | 3.3% of film | punctuation only | 30 such beats would fill the film |
| 24 s | 500 ms | 2.1% of film | punctuation only | 48 such beats would fill the film |
| 30 s | 500 ms | 1.7% of film | punctuation only | 60 such beats would fill the film |
| 45 s | 500 ms | 1.1% of film | punctuation only | 90 such beats would fill the film |
| 60 s | 500 ms | 0.8% of film | punctuation only | 120 such beats would fill the film |
| 90 s | 500 ms | 0.6% of film | punctuation only | 180 such beats would fill the film |

### C8. Easing progress samples



## Appendix D — QC, accessibility, sound sync and failure diagnostics

### D1. Frame-by-frame QC checklist

| # | Check | Review at | Method |
| --- | --- | --- | --- |
| 1 | First frame: hook element present within 33–200 ms, no empty/black opener unless briefed. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 1 | First frame: hook element present within 33–200 ms, no empty/black opener unless briefed. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 1 | First frame: hook element present within 33–200 ms, no empty/black opener unless briefed. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 2 | Protagonist identifiable in every phase; eye never has to search for the subject. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 2 | Protagonist identifiable in every phase; eye never has to search for the subject. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 2 | Protagonist identifiable in every phase; eye never has to search for the subject. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 3 | One accent colour; semantic colour only at true state change. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 3 | One accent colour; semantic colour only at true state change. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 3 | One accent colour; semantic colour only at true state change. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 4 | Endpoints readable; abstraction confined to mid-travel. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 4 | Endpoints readable; abstraction confined to mid-travel. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 4 | Endpoints readable; abstraction confined to mid-travel. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 5 | Hold after arrival ≥600 ms (claim) / ≥1300 ms (one word) / ≥1500 ms (logo). | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 5 | Hold after arrival ≥600 ms (claim) / ≥1300 ms (one word) / ≥1500 ms (logo). | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 5 | Hold after arrival ≥600 ms (claim) / ≥1300 ms (one word) / ≥1500 ms (logo). | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 6 | Exit faster than entrance; next beat overlaps 100–400 ms early. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 6 | Exit faster than entrance; next beat overlaps 100–400 ms early. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 6 | Exit faster than entrance; next beat overlaps 100–400 ms early. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 7 | No invented UI, metrics, logos or process steps; illustrative data labelled. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 7 | No invented UI, metrics, logos or process steps; illustrative data labelled. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 7 | No invented UI, metrics, logos or process steps; illustrative data labelled. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 8 | Text legible at delivery size on a phone; safe zones respected in 9:16. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 8 | Text legible at delivery size on a phone; safe zones respected in 9:16. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 8 | Text legible at delivery size on a phone; safe zones respected in 9:16. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 9 | Sound cues only on peak/arrival; silence in holds; −14 LUFS, TP ≤ −1 dBTP. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 9 | Sound cues only on peak/arrival; silence in holds; −14 LUFS, TP ≤ −1 dBTP. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 9 | Sound cues only on peak/arrival; silence in holds; −14 LUFS, TP ≤ −1 dBTP. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |
| 10 | Reduced-motion variant exists (see D2); muted viewing still tells the story. | 24 fps | step frame-by-frame; phase boundaries ±1 frame = ±42 ms |
| 10 | Reduced-motion variant exists (see D2); muted viewing still tells the story. | 30 fps | step frame-by-frame; phase boundaries ±1 frame = ±33 ms |
| 10 | Reduced-motion variant exists (see D2); muted viewing still tells the story. | 60 fps | step frame-by-frame; phase boundaries ±1 frame = ±17 ms |

### D2. Accessibility and reduced-motion equivalents

| Need | Equivalent design | Principle |
| --- | --- | --- |
| Vestibular / reduced motion | Replace travel with crossfade + scale ≤1.03; keep state change and hold identical | Meaning preserved, motion removed |
| Muted autoplay | Type carries claim; proof is a UI state, not a voiceover line | Story readable silent |
| Captions (VO films) | Caption line never overlaps technique's focal area; kinetic type and captions do not duplicate | One reading task at a time |
| Colour-vision deficiency | Semantic states also differ by icon/label/position, never colour alone | Tick + label, not just green |
| Photosensitivity | No flash >3 per second; bloom/wash punctuation ≤400 ms and ≤1 per beat | Stay within broadcast flash guidance |
| Low vision | Focal text ≥28 px at 1080p equivalent; contrast ≥4.5:1 for essential text | Check at delivery size |
| Cognitive load | One idea per beat; hold scales with word count (~180 ms/word) | Reading time protected |

### D3. Sound-sync map

| Phase | Cue offset | Cue | Level guidance |
| --- | --- | --- | --- |
| Box draws on | 0 ms | none or room tone | — |
| Cursor grabs handle | 500 ms | none or room tone | — |
| Snap + settle | 1200 ms | soft pop / landing | −18 to −12 dBFS peak, short decay |
| Release / deselect | 1500 ms | none or room tone | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Set feels static | Boxes drawn but never manipulated | Cursor drag + snap + dimension updates. |
| Drag feels glued | Box moves exactly with cursor | 80 ms lag, same easing. |
| Guides distract | Guides always visible | Appear near alignment only, flash, fade. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `10-chip-collapse.md` · Next: `12-giant-type.md` · Index: `README.md`

> **Deduplicated (v1.1):** 177 combinatorial variants (same pattern across runtimes/formats/tones/scenarios) collapsed. Adapt the kept examples: scale by runtime share (hook 0-15%, product ~25%, demo 30-70%, payoff 70-85%, lockup 85-100%), recompose never crop for 9:16/1:1/4:5, swap tone/scenario words only — grammar unchanged.
