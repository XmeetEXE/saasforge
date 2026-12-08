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

### Selection box set design as Hook (0–15%) — 6 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.36 s (6.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.07 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.16 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.20 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Hook (0–15%) — 6 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.42 s (7.1% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.10 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.23 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.29 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Hook (0–15%) — 15 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.50 s (3.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.13 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.32 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.39 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Hook (0–15%) — 15 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.36 s (2.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.07 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.16 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.20 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Hook (0–15%) — 15 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.42 s (2.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.10 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.23 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.29 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Hook (0–15%) — 24 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.13 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.32 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.39 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Hook (0–15%) — 24 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.36 s (1.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.07 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.16 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.20 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Hook (0–15%) — 24 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.42 s (1.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.10 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.23 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.29 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Hook (0–15%) — 30 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.13 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.32 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.39 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Hook (0–15%) — 30 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.36 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.07 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.16 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.20 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Hook (0–15%) — 30 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.42 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.10 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.23 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.29 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Hook (0–15%) — 60 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.13 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.32 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.39 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Hook (0–15%) — 60 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.36 s (0.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.07 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.16 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.20 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Hook (0–15%) — 60 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.42 s (0.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.00 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.10 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 0.23 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 0.29 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.90 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 1.03 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 1.22 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 1.29 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 1.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 6 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.9 s, runs ≈0.36 s (6.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.90 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 0.97 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 1.06 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 1.10 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 0.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 6 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 0.9 s, runs ≈0.42 s (7.1% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 0.90 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 1.00 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 1.13 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 1.19 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 1.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 15 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.2 s, runs ≈0.50 s (3.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 2.25 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 2.38 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 2.57 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 2.64 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 2.50 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 15 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.2 s, runs ≈0.36 s (2.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 2.25 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 2.32 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 2.41 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 2.45 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 2.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 15 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 2.2 s, runs ≈0.42 s (2.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 2.25 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 2.35 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 2.48 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 2.54 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 2.36 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 24 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.6 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 3.60 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 3.73 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 3.92 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 3.99 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 3.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 24 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.6 s, runs ≈0.36 s (1.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 3.60 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 3.67 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 3.76 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 3.80 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 3.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 24 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 3.6 s, runs ≈0.42 s (1.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 3.60 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 3.70 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 3.83 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 3.89 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 3.71 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 30 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.5 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 4.50 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 4.63 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 4.82 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 4.89 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 4.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 30 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.5 s, runs ≈0.36 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 4.50 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 4.57 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 4.66 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 4.70 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 4.51 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 30 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 4.5 s, runs ≈0.42 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 4.50 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 4.60 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 4.73 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 4.79 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 4.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 60 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 9.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 9.00 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 9.13 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 9.32 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 9.39 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 9.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 60 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 9.0 s, runs ≈0.36 s (0.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 9.00 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 9.07 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 9.16 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 9.20 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 9.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Claim beat — 60 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 9.0 s, runs ≈0.42 s (0.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 9.00 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 9.10 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 9.23 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 9.29 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 9.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 1.50 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 1.63 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 1.82 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 1.89 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 1.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 6 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 1.5 s, runs ≈0.36 s (6.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 1.50 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 1.57 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 1.66 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 1.70 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 1.51 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 6 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 1.5 s, runs ≈0.42 s (7.1% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 1.50 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 1.60 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 1.73 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 1.79 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 1.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 15 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.8 s, runs ≈0.50 s (3.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 3.75 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 3.88 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 4.07 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 4.14 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 4.00 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 15 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.8 s, runs ≈0.36 s (2.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 3.75 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 3.82 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 3.91 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 3.95 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 3.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 15 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 3.8 s, runs ≈0.42 s (2.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 3.75 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 3.85 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 3.98 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 4.04 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 3.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 24 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.0 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 6.00 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 6.13 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 6.32 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 6.39 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 6.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 24 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.0 s, runs ≈0.36 s (1.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 6.00 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 6.07 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 6.16 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 6.20 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 6.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 24 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 6.0 s, runs ≈0.42 s (1.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 6.00 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 6.10 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 6.23 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 6.29 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 6.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 30 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 7.5 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 7.50 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 7.63 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 7.82 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 7.89 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 7.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 30 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 7.5 s, runs ≈0.36 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 7.50 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 7.57 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 7.66 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 7.70 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 7.51 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 30 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 7.5 s, runs ≈0.42 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 7.50 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 7.60 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 7.73 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 7.79 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 7.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 60 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 15.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 15.00 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 15.13 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 15.32 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 15.39 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 15.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 60 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 15.0 s, runs ≈0.36 s (0.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 15.00 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 15.07 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 15.16 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 15.20 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 15.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Product entry (~25%) — 60 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 15.0 s, runs ≈0.42 s (0.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 15.00 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 15.10 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 15.23 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 15.29 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 15.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 2.70 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 2.83 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 3.02 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 3.09 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 2.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 6 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.7 s, runs ≈0.36 s (6.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 2.70 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 2.77 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 2.86 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 2.90 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 2.71 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 6 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 2.7 s, runs ≈0.42 s (7.1% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 2.70 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 2.80 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 2.93 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 2.99 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 2.81 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 15 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.8 s, runs ≈0.50 s (3.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 6.75 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 6.88 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 7.07 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 7.14 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 7.00 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 15 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.8 s, runs ≈0.36 s (2.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 6.75 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 6.82 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 6.91 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 6.95 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 6.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 15 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 6.8 s, runs ≈0.42 s (2.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 6.75 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 6.85 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 6.98 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 7.04 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 6.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 24 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 10.80 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 10.93 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 11.12 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 11.19 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 11.05 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 24 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.36 s (1.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 10.80 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 10.87 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 10.96 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 11.00 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 10.81 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 24 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 10.8 s, runs ≈0.42 s (1.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 10.80 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 10.90 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 11.03 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 11.09 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 10.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 30 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.5 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 13.50 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 13.63 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 13.82 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 13.89 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 13.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 30 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.5 s, runs ≈0.36 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 13.50 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 13.57 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 13.66 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 13.70 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 13.51 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 30 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 13.5 s, runs ≈0.42 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 13.50 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 13.60 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 13.73 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 13.79 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 13.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 60 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 27.00 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 27.13 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 27.32 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 27.39 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 27.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 60 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.0 s, runs ≈0.36 s (0.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 27.00 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 27.07 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 27.16 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 27.20 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 27.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Demo story (30–70%) — 60 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 27.0 s, runs ≈0.42 s (0.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 27.00 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 27.10 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 27.23 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 27.29 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 27.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 4.32 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 4.45 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 4.64 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 4.71 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 4.57 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 6 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.3 s, runs ≈0.36 s (6.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 4.32 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 4.39 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 4.48 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 4.52 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 4.33 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 6 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 4.3 s, runs ≈0.42 s (7.1% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 4.32 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 4.42 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 4.55 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 4.61 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 4.43 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 15 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈0.50 s (3.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 10.80 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 10.93 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 11.12 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 11.19 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 11.05 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 15 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.36 s (2.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 10.80 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 10.87 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 10.96 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 11.00 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 10.81 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 15 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 10.8 s, runs ≈0.42 s (2.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 10.80 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 10.90 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 11.03 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 11.09 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 10.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 24 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 17.3 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 17.28 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 17.41 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 17.60 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 17.67 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 17.53 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 24 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 17.3 s, runs ≈0.36 s (1.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 17.28 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 17.35 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 17.44 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 17.48 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 17.29 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 24 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 17.3 s, runs ≈0.42 s (1.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 17.28 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 17.38 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 17.51 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 17.57 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 17.39 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 30 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 21.6 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 21.60 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 21.73 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 21.92 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 21.99 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 21.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 30 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 21.6 s, runs ≈0.36 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 21.60 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 21.67 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 21.76 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 21.80 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 21.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 30 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 21.6 s, runs ≈0.42 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 21.60 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 21.70 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 21.83 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 21.89 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 21.71 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 60 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 43.2 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 43.20 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 43.33 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 43.52 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 43.59 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 43.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 60 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 43.2 s, runs ≈0.36 s (0.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 43.20 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 43.27 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 43.36 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 43.40 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 43.21 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Proof beat — 60 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 43.2 s, runs ≈0.42 s (0.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 43.20 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 43.30 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 43.43 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 43.49 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 43.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 4.80 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 4.93 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 5.12 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 5.19 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 5.05 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 6 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.8 s, runs ≈0.36 s (6.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 4.80 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 4.87 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 4.96 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 5.00 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 4.81 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 6 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 4.8 s, runs ≈0.42 s (7.1% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 4.80 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 4.90 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 5.03 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 5.09 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 4.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 15 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 12.0 s, runs ≈0.50 s (3.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 12.00 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 12.13 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 12.32 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 12.39 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 12.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 15 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 12.0 s, runs ≈0.36 s (2.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 12.00 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 12.07 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 12.16 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 12.20 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 12.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 15 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 12.0 s, runs ≈0.42 s (2.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 12.00 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 12.10 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 12.23 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 12.29 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 12.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 24 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 19.2 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 19.20 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 19.33 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 19.52 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 19.59 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 19.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 24 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 19.2 s, runs ≈0.36 s (1.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 19.20 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 19.27 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 19.36 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 19.40 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 19.21 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 24 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 19.2 s, runs ≈0.42 s (1.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 19.20 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 19.30 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 19.43 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 19.49 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 19.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 30 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 24.0 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 24.00 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 24.13 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 24.32 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 24.39 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 24.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 30 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 24.0 s, runs ≈0.36 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 24.00 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 24.07 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 24.16 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 24.20 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 24.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 30 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 24.0 s, runs ≈0.42 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 24.00 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 24.10 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 24.23 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 24.29 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 24.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 60 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 48.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 48.00 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 48.13 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 48.32 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 48.39 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 48.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 60 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 48.0 s, runs ≈0.36 s (0.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 48.00 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 48.07 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 48.16 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 48.20 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 48.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Payoff (70–85%) — 60 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 48.0 s, runs ≈0.42 s (0.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 48.00 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 48.10 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 48.23 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 48.29 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 48.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 3.30 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 3.43 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 3.62 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 3.69 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 3.55 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 6 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.3 s, runs ≈0.36 s (6.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 3.30 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 3.37 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 3.46 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 3.50 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 3.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 6 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 3.3 s, runs ≈0.42 s (7.1% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 3.30 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 3.40 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 3.53 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 3.59 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 3.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 15 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 8.2 s, runs ≈0.50 s (3.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 8.25 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 8.38 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 8.57 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 8.64 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 8.50 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 15 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 8.2 s, runs ≈0.36 s (2.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 8.25 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 8.32 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 8.41 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 8.45 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 8.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 15 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 8.2 s, runs ≈0.42 s (2.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 8.25 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 8.35 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 8.48 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 8.54 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 8.36 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 24 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.2 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 13.20 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 13.33 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 13.52 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 13.59 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 13.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 24 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.2 s, runs ≈0.36 s (1.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 13.20 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 13.27 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 13.36 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 13.40 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 13.21 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 24 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 13.2 s, runs ≈0.42 s (1.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 13.20 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 13.30 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 13.43 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 13.49 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 13.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 30 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 16.5 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 16.50 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 16.63 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 16.82 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 16.89 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 16.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 30 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 16.5 s, runs ≈0.36 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 16.50 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 16.57 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 16.66 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 16.70 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 16.51 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 30 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 16.5 s, runs ≈0.42 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 16.50 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 16.60 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 16.73 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 16.79 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 16.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 60 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 33.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 33.00 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 33.13 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 33.32 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 33.39 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 33.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 60 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 33.0 s, runs ≈0.36 s (0.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 33.00 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 33.07 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 33.16 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 33.20 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 33.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Chapter punctuation — 60 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 33.0 s, runs ≈0.42 s (0.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 33.00 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 33.10 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 33.23 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 33.29 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 33.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈0.50 s (8.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 5.52 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 5.65 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 5.84 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 5.91 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 5.77 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 6 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 5.5 s, runs ≈0.36 s (6.0% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 5.52 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 5.59 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 5.68 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 5.72 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 5.53 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 6 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 5.5 s, runs ≈0.42 s (7.1% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 5.52 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 5.62 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 5.75 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 5.81 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 5.63 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 15 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.8 s, runs ≈0.50 s (3.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 13.80 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 13.93 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 14.12 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 14.19 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 14.05 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 15 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.8 s, runs ≈0.36 s (2.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 13.80 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 13.87 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 13.96 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 14.00 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 13.81 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 15 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 13.8 s, runs ≈0.42 s (2.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 13.80 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 13.90 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 14.03 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 14.09 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 13.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 24 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 22.1 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 22.08 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 22.21 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 22.40 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 22.47 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 22.33 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 24 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 22.1 s, runs ≈0.36 s (1.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 22.08 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 22.15 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 22.24 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 22.28 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 22.09 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 24 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 22.1 s, runs ≈0.42 s (1.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 22.08 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 22.18 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 22.31 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 22.37 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 22.19 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 30 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.6 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 27.60 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 27.73 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 27.92 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 27.99 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 27.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 30 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.6 s, runs ≈0.36 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 27.60 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 27.67 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 27.76 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 27.80 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 27.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 30 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 27.6 s, runs ≈0.42 s (1.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 27.60 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 27.70 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 27.83 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 27.89 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 27.71 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 60 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 55.2 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 55.20 s | 132 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 55.33 s | 184 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 55.52 s | 79 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 55.59 s | 105 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 55.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 60 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 55.2 s, runs ≈0.36 s (0.6% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 55.20 s | 68 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 55.27 s | 95 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 55.36 s | 41 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 55.40 s | 55 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 55.21 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Selection box set design as Lockup (85–100%) — 60 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 55.2 s, runs ≈0.42 s (0.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Box draws on | 55.20 s | 95 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dimension labe |
| Cursor grabs handle | 55.30 s | 133 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; guides appea |
| Snap + settle | 55.43 s | 57 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updates. |
| Release / deselect | 55.49 s | 76 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as finished de |
| Next beat overlap | 55.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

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
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Demo spine: Selection box set design

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Payoff: Selection box set design

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Motif return: Selection box set design

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Lockup: Selection box set design

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Invoicing — Hook: Selection box set design

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Selection box set design

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Demo spine: Selection box set design

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Payoff: Selection box set design

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Motif return: Selection box set design

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Lockup: Selection box set design

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Onboarding — Hook: Selection box set design

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Claim→proof: Selection box set design

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Demo spine: Selection box set design

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Payoff: Selection box set design

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Motif return: Selection box set design

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Lockup: Selection box set design

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Design Tooling — Hook: Selection box set design

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Claim→proof: Selection box set design

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Demo spine: Selection box set design

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Payoff: Selection box set design

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Motif return: Selection box set design

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Lockup: Selection box set design

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Voice Agent — Hook: Selection box set design

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Claim→proof: Selection box set design

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Demo spine: Selection box set design

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Payoff: Selection box set design

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Motif return: Selection box set design

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Lockup: Selection box set design

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Security — Hook: Selection box set design

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Claim→proof: Selection box set design

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Demo spine: Selection box set design

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Payoff: Selection box set design

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Motif return: Selection box set design

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Lockup: Selection box set design

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Analytics — Hook: Selection box set design

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Claim→proof: Selection box set design

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Demo spine: Selection box set design

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Payoff: Selection box set design

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Motif return: Selection box set design

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Lockup: Selection box set design

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Support Inbox — Hook: Selection box set design

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Claim→proof: Selection box set design

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Demo spine: Selection box set design

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Payoff: Selection box set design

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Motif return: Selection box set design

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Lockup: Selection box set design

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Scheduling — Hook: Selection box set design

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Claim→proof: Selection box set design

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Demo spine: Selection box set design

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Payoff: Selection box set design

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Motif return: Selection box set design

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Lockup: Selection box set design

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Docs Collaboration — Hook: Selection box set design

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Claim→proof: Selection box set design

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Demo spine: Selection box set design

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Payoff: Selection box set design

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Motif return: Selection box set design

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Lockup: Selection box set design

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### E-Commerce Ops — Hook: Selection box set design

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Claim→proof: Selection box set design

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Demo spine: Selection box set design

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Payoff: Selection box set design

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Motif return: Selection box set design

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Lockup: Selection box set design

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### Developer Platform — Hook: Selection box set design

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Claim→proof: Selection box set design

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Demo spine: Selection box set design

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Payoff: Selection box set design

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Motif return: Selection box set design

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Lockup: Selection box set design

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Box draws on | 0 ms | 500 ms | Outline strokes around element (SVG rect draw or scaleX/Y edges), handles pop stagger 40–80 ms, dime |
| Cursor grabs handle | 500 ms | 700 ms | Cursor hops to handle, dwell 250 ms, drags; box lags cursor ~80 ms; element resizes/reflows live; gu |
| Snap + settle | 1200 ms | 300 ms | Element snaps to guide (4–8 px magnetic settle, 120 ms), guide flashes accent, dimension label updat |
| Release / deselect | 1500 ms | 400 ms | Cursor releases, handles fade, outline thins to hairline or dissolves; element now stands alone as f |
| Hold / read | 1900 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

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

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |
| `back.out(1.4)` | 0% | 38% | 67% | 86% | 99% | 105% | 107% | 106% | 104% | 101% | 100% | 7.1% | 14% | 33% | 4.40× |
| `power2.out` | 0% | 27% | 49% | 66% | 78% | 88% | 94% | 97% | 99% | 100% | 100% | — | 21% | 54% | 3.00× |

### C9. Element count, blur and frame-cost budget

Filter blur and large-area compositing dominate frame cost in browser-based renders (HyperFrames/GSAP). Cost index is a relative planning heuristic (elements × blur radius × area factor), not a benchmark: keep simultaneous blurred area low, prefer transform/opacity, and pre-render static glow. At 60 fps the frame budget is 16.7 ms; at 24 fps 41.7 ms — the same scene can be safe at 24 and drop frames at 60.

| Simultaneous elements | Blur radius | Relative cost index | Budget | Guidance |
| --- | --- | --- | --- | --- |
| 1 | 0 px | 1 | safe | transform+opacity only |
| 1 | 4 px | 3 | safe | limit blurred area; will-change sparingly |
| 1 | 8 px | 5 | safe | limit blurred area; will-change sparingly |
| 1 | 12 px | 8 | safe | limit blurred area; will-change sparingly |
| 1 | 20 px | 12 | safe | limit blurred area; will-change sparingly |
| 3 | 0 px | 3 | safe | transform+opacity only |
| 3 | 4 px | 10 | safe | limit blurred area; will-change sparingly |
| 3 | 8 px | 16 | safe | limit blurred area; will-change sparingly |
| 3 | 12 px | 23 | safe | limit blurred area; will-change sparingly |
| 3 | 20 px | 36 | watch | limit blurred area; will-change sparingly |
| 5 | 0 px | 5 | safe | transform+opacity only |
| 5 | 4 px | 16 | safe | limit blurred area; will-change sparingly |
| 5 | 8 px | 27 | watch | limit blurred area; will-change sparingly |
| 5 | 12 px | 38 | watch | limit blurred area; will-change sparingly |
| 5 | 20 px | 60 | pre-render / reduce | limit blurred area; will-change sparingly |
| 9 | 0 px | 9 | safe | transform+opacity only |
| 9 | 4 px | 29 | watch | limit blurred area; will-change sparingly |
| 9 | 8 px | 49 | watch | limit blurred area; will-change sparingly |
| 9 | 12 px | 68 | pre-render / reduce | limit blurred area; will-change sparingly |
| 9 | 20 px | 108 | pre-render / reduce | limit blurred area; will-change sparingly |
| 15 | 0 px | 15 | safe | transform+opacity only |
| 15 | 4 px | 48 | watch | limit blurred area; will-change sparingly |
| 15 | 8 px | 81 | pre-render / reduce | limit blurred area; will-change sparingly |
| 15 | 12 px | 114 | pre-render / reduce | limit blurred area; will-change sparingly |
| 15 | 20 px | 180 | pre-render / reduce | limit blurred area; will-change sparingly |
| 24 | 0 px | 24 | safe | transform+opacity only |
| 24 | 4 px | 77 | pre-render / reduce | limit blurred area; will-change sparingly |
| 24 | 8 px | 130 | pre-render / reduce | limit blurred area; will-change sparingly |
| 24 | 12 px | 182 | pre-render / reduce | limit blurred area; will-change sparingly |
| 24 | 20 px | 288 | pre-render / reduce | limit blurred area; will-change sparingly |
| 40 | 0 px | 40 | watch | transform+opacity only |
| 40 | 4 px | 128 | pre-render / reduce | limit blurred area; will-change sparingly |
| 40 | 8 px | 216 | pre-render / reduce | limit blurred area; will-change sparingly |
| 40 | 12 px | 304 | pre-render / reduce | limit blurred area; will-change sparingly |
| 40 | 20 px | 480 | pre-render / reduce | limit blurred area; will-change sparingly |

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
