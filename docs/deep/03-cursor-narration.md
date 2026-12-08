# Deep dive — Cursor narration

*Also called: cursor as actor, pointer protagonist. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

The mouse cursor is cast as the film's protagonist: it enters with intent, travels on curved paths, hesitates, clicks, drags, and triggers every proof. The viewer follows a character performing the workflow, not a screen recording with a pointer wandering over it.

## Narrative job

Cursor narration proves 'a human does this easily'. It supplies causality (click → state change), directs attention (the eye follows the cursor involuntarily), and bridges scenes (cursor drags the headline, pulls the next panel in, clicks the word 'clicks').

## Use it when

- Workflow demos where the sequence of actions is the story.
- Selection-box / design-tool set design.
- Any beat needing a cause for a UI state change.
- Comedy/personality: hesitation, double-take, confident swoop.

## Avoid it when

- Mobile-first products where touch is truth — use a touch dot/ripple grammar instead, honestly.
- Ambient/brand beats with no action; a cursor idling centre-frame looks like a screen recording accident.
- Clicks on controls that do not exist in the real product (UI accuracy law).

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Never pop centre-frame. |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop. |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highlight during dwell. |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of dip bottom. |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms early. |
| **Total (typical)** |  | **1960 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Hop duration | 250–900 ms by distance | ~1.1 ms/px, clamp 300–800 | Distance-proportional: a 900 ms hop across 80 px looks drunk; 250 ms across 1400 px teleports. |
| Path curvature | 1.0–1.8 (MotionPath curviness) | 1.4 | Straight lines = robot. Excess curve = joyride. Arc should bow toward the direction of reading (down-right). |
| Dwell | 200–500 ms | 350 ms | Below 200 ms the click feels accidental; above 500 ms needs a reason (reading, choosing between options). |
| Click dip | 70–150 ms total, scale 0.82–0.9 | 110 ms, 0.85 | Dip + ripple + state change must be frame-synced; a late UI response reads as lag, i.e. slow product. |
| Cursor size | 28–44 px at 1080p | 36 px | Larger than OS cursor (legibility), smaller than a mascot. 3D/glossy cursor only if brand grammar supports it. |
| Park position | lower-third, off UI text | — | Between beats the cursor waits somewhere neutral; never covering the proof it just triggered. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `power3.inOut` | 0% | 0% | 1% | 6% | 20% | 50% | 80% | 94% | 99% | 100% | 100% | — | 50% | 67% | 3.99× |
| `power2.out` | 0% | 27% | 49% | 66% | 78% | 88% | 94% | 97% | 99% | 100% | 100% | — | 21% | 54% | 3.00× |
| `power2.in` | 0% | 0% | 1% | 3% | 6% | 12% | 22% | 34% | 51% | 73% | 100% | — | 79% | 97% | 3.00× |
| `sine.inOut` | -0% | 2% | 10% | 21% | 35% | 50% | 65% | 79% | 90% | 98% | 100% | — | 50% | 80% | 1.57× |

## GSAP implementation

```js
// Cursor beat: hop -> dwell -> click -> consequence.
// Requires MotionPathPlugin. Points are absolute stage coords.
function cursorBeat(tl, cursor, ripple, pts, at, hop = 0.7, dwell = 0.35) {
  tl.to(cursor, { motionPath: { path: pts, curviness: 1.4 },
                  duration: hop, ease: "power2.inOut" }, at)
    // dwell: target pre-highlights while cursor aims
    .to(".target", { boxShadow: "0 0 0 3px var(--accent-soft)",
                     duration: 0.2 }, at + hop)
    .to(cursor, { scale: 0.85, duration: 0.09, ease: "power2.in" },
        at + hop + dwell)
    .to(cursor, { scale: 1, duration: 0.12, ease: "power2.out" },
        at + hop + dwell + 0.09)
    .fromTo(ripple, { scale: 0, opacity: 0.7 },
      { scale: 2.4, opacity: 0, duration: 0.45, ease: "power2.out" },
      at + hop + dwell + 0.05);
  // UI consequence starts <=60ms after dip bottom (at+hop+dwell+0.09).
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Drag narration | Cursor grabs a card (card lifts, shadow grows, scale 1.03), drags on a path, drop zone glows, card shrinks into slot. Drag proves spatial workflows. | See scenario library (Appendix B) for category fits |
| Selection drag | Cursor drags a selection box; box lags cursor ~80 ms, guides follow box. Design-tool grammar. | See scenario library (Appendix B) for category fits |
| Cursor as transition origin | Click ignites a bloom/wipe from the click point; next scene grows from where the cursor acted. | See scenario library (Appendix B) for category fits |
| Hesitation comedy | Cursor approaches wrong option, pauses 600 ms, retreats to right one. Humanises; use once. | See scenario library (Appendix B) for category fits |
| Multi-cursor collaboration | Two/three coloured cursors with name flags converge on one document. Proves multiplayer; stagger entrances 200–300 ms. | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Straight-line hops | Ruler-straight constant-speed motion = screen recording. | Curved path, power2.inOut, distance-proportional duration. |
| Click without dwell | State changes before viewer registers target; causality lost. | 200–500 ms dwell + target pre-highlight. |
| UI responds late | Click, pause, then change = product feels laggy. | Consequence within 30–60 ms of dip bottom. |
| Cursor covers proof | Pointer parks on the number/check it triggered. | Park lower-third or retreat 120–200 px after click. |
| Cursor teleports between scenes | Continuity breaks; protagonist vanishes. | Cursor travels, morphs, or is carried by camera between beats. |
| Ripple on every click | Effect spam; clicks stop meaning anything. | Ripple on narrative clicks only; micro-clicks get dip alone. |

## Fictional worked examples

- **Nimbus (fictional):** Cursor drags 'Renew passport' card into Today column; card shrinks 0.35 into slot, streak pill checks. Drag is the proof.
- **Atelier (fictional design tool):** Cursor drags headline bars inside selection boxes, resizing type in 3D; set design and demo are one gesture.
- **Ledgerly (fictional):** Cursor hovers 'Approve' 450 ms (amount reads), clicks, pill morphs to Paid. Dwell sells care with money.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 700 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Cursor narration as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.09 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.29 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.41 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.45 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Hook (0–15%) — 6 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.05 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.15 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.21 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.23 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Hook (0–15%) — 6 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.06 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.21 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.30 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.33 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Hook (0–15%) — 15 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.09 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.29 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.41 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.45 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Hook (0–15%) — 15 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.05 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.15 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.21 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.23 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Hook (0–15%) — 15 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.06 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.21 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.30 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.33 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Hook (0–15%) — 24 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.09 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.29 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.41 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.45 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Hook (0–15%) — 24 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.05 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.15 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.21 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.23 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Hook (0–15%) — 24 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.06 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.21 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.30 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.33 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Hook (0–15%) — 30 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.09 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.29 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.41 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.45 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Hook (0–15%) — 30 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.05 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.15 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.21 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.23 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Hook (0–15%) — 30 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.06 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.21 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.30 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.33 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Hook (0–15%) — 60 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.09 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.29 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.41 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.45 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Hook (0–15%) — 60 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.05 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.15 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.21 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.23 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Hook (0–15%) — 60 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.00 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.06 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 0.21 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 0.30 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 0.33 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 0.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.90 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.99 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 1.19 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 1.31 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 1.35 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 1.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 6 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.9 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.90 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.95 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 1.05 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 1.11 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 1.13 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 1.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 6 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 0.9 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 0.90 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 0.96 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 1.11 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 1.20 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 1.23 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 1.16 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 15 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.2 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 2.25 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 2.34 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 2.54 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 2.66 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 2.70 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 2.70 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 15 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.2 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 2.25 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 2.30 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 2.40 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 2.46 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 2.48 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 2.36 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 15 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 2.2 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 2.25 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 2.31 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 2.46 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 2.55 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 2.58 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 2.51 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 24 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.6 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 3.60 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 3.69 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 3.89 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 4.01 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 4.05 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 4.05 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 24 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.6 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 3.60 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 3.65 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 3.75 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 3.81 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 3.83 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 3.71 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 24 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 3.6 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 3.60 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 3.66 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 3.81 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 3.90 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 3.93 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 3.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 30 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.5 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 4.50 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 4.59 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 4.79 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 4.91 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 4.95 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 4.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 30 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.5 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 4.50 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 4.55 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 4.65 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 4.71 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 4.73 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 4.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 30 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 4.5 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 4.50 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 4.56 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 4.71 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 4.80 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 4.83 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 4.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 60 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 9.0 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 9.00 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 9.09 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 9.29 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 9.41 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 9.45 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 9.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 60 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 9.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 9.00 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 9.05 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 9.15 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 9.21 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 9.23 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 9.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Claim beat — 60 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 9.0 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 9.00 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 9.06 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 9.21 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 9.30 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 9.33 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 9.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 1.50 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 1.59 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 1.79 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 1.91 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 1.95 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 1.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 6 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 1.5 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 1.50 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 1.55 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 1.65 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 1.71 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 1.73 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 1.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 6 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 1.5 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 1.50 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 1.56 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 1.71 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 1.80 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 1.83 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 1.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 15 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.8 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 3.75 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 3.84 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 4.04 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 4.16 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 4.20 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 4.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 15 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.8 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 3.75 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 3.80 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 3.90 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 3.96 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 3.98 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 3.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 15 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 3.8 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 3.75 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 3.81 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 3.96 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 4.05 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 4.08 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 4.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 24 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.0 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 6.00 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 6.09 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 6.29 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 6.41 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 6.45 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 6.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 24 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.0 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 6.00 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 6.05 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 6.15 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 6.21 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 6.23 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 6.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 24 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 6.0 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 6.00 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 6.06 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 6.21 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 6.30 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 6.33 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 6.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 30 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 7.5 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 7.50 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 7.59 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 7.79 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 7.91 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 7.95 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 7.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 30 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 7.5 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 7.50 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 7.55 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 7.65 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 7.71 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 7.73 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 7.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 30 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 7.5 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 7.50 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 7.56 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 7.71 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 7.80 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 7.83 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 7.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 60 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 15.0 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 15.00 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 15.09 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 15.29 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 15.41 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 15.45 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 15.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 60 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 15.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 15.00 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 15.05 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 15.15 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 15.21 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 15.23 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 15.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Product entry (~25%) — 60 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 15.0 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 15.00 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 15.06 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 15.21 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 15.30 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 15.33 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 15.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 2.70 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 2.79 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 2.99 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 3.11 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 3.15 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 3.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 6 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.7 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 2.70 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 2.75 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 2.85 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 2.91 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 2.93 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 2.81 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 6 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 2.7 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 2.70 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 2.76 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 2.91 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 3.00 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 3.03 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 2.96 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 15 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.8 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 6.75 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 6.84 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 7.04 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 7.16 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 7.20 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 7.20 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 15 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.8 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 6.75 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 6.80 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 6.90 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 6.96 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 6.98 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 6.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 15 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 6.8 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 6.75 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 6.81 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 6.96 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 7.05 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 7.08 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 7.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 24 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 10.80 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 10.89 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 11.09 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 11.21 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 11.25 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 11.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 24 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 10.80 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 10.85 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 10.95 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 11.01 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 11.03 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 10.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 24 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 10.8 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 10.80 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 10.86 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 11.01 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 11.10 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 11.13 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 11.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 30 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.5 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 13.50 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 13.59 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 13.79 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 13.91 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 13.95 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 13.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 30 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.5 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 13.50 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 13.55 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 13.65 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 13.71 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 13.73 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 13.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 30 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 13.5 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 13.50 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 13.56 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 13.71 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 13.80 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 13.83 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 13.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 60 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.0 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 27.00 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 27.09 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 27.29 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 27.41 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 27.45 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 27.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 60 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 27.00 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 27.05 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 27.15 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 27.21 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 27.23 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 27.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Demo story (30–70%) — 60 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 27.0 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 27.00 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 27.06 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 27.21 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 27.30 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 27.33 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 27.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 4.32 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 4.41 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 4.61 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 4.73 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 4.77 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 4.77 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 6 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.3 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 4.32 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 4.37 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 4.47 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 4.53 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 4.55 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 4.43 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 6 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 4.3 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 4.32 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 4.38 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 4.53 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 4.62 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 4.65 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 4.58 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 15 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 10.80 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 10.89 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 11.09 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 11.21 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 11.25 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 11.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 15 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 10.80 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 10.85 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 10.95 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 11.01 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 11.03 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 10.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 15 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 10.8 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 10.80 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 10.86 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 11.01 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 11.10 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 11.13 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 11.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 24 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 17.3 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 17.28 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 17.37 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 17.57 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 17.69 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 17.73 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 17.73 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 24 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 17.3 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 17.28 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 17.33 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 17.43 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 17.49 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 17.51 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 17.39 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 24 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 17.3 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 17.28 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 17.34 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 17.49 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 17.58 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 17.61 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 17.54 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 30 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 21.6 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 21.60 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 21.69 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 21.89 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 22.01 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 22.05 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 22.05 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 30 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 21.6 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 21.60 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 21.65 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 21.75 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 21.81 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 21.83 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 21.71 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 30 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 21.6 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 21.60 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 21.66 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 21.81 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 21.90 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 21.93 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 21.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 60 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 43.2 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 43.20 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 43.29 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 43.49 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 43.61 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 43.65 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 43.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 60 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 43.2 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 43.20 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 43.25 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 43.35 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 43.41 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 43.43 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 43.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Proof beat — 60 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 43.2 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 43.20 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 43.26 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 43.41 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 43.50 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 43.53 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 43.46 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 4.80 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 4.89 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 5.09 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 5.21 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 5.25 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 5.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 6 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.8 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 4.80 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 4.85 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 4.95 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 5.01 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 5.03 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 4.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 6 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 4.8 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 4.80 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 4.86 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 5.01 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 5.10 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 5.13 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 5.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 15 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 12.0 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 12.00 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 12.09 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 12.29 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 12.41 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 12.45 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 12.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 15 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 12.0 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 12.00 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 12.05 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 12.15 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 12.21 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 12.23 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 12.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 15 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 12.0 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 12.00 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 12.06 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 12.21 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 12.30 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 12.33 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 12.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 24 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 19.2 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 19.20 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 19.29 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 19.49 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 19.61 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 19.65 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 19.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 24 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 19.2 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 19.20 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 19.25 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 19.35 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 19.41 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 19.43 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 19.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 24 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 19.2 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 19.20 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 19.26 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 19.41 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 19.50 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 19.53 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 19.46 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 30 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 24.0 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 24.00 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 24.09 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 24.29 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 24.41 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 24.45 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 24.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 30 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 24.0 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 24.00 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 24.05 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 24.15 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 24.21 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 24.23 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 24.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 30 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 24.0 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 24.00 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 24.06 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 24.21 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 24.30 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 24.33 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 24.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 60 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 48.0 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 48.00 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 48.09 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 48.29 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 48.41 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 48.45 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 48.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 60 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 48.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 48.00 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 48.05 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 48.15 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 48.21 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 48.23 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 48.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Payoff (70–85%) — 60 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 48.0 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 48.00 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 48.06 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 48.21 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 48.30 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 48.33 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 48.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 3.30 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 3.39 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 3.59 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 3.71 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 3.75 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 3.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 6 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.3 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 3.30 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 3.35 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 3.45 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 3.51 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 3.53 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 3.41 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 6 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 3.3 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 3.30 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 3.36 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 3.51 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 3.60 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 3.63 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 3.56 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 15 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 8.2 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 8.25 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 8.34 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 8.54 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 8.66 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 8.70 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 8.70 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 15 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 8.2 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 8.25 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 8.30 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 8.40 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 8.46 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 8.48 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 8.36 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 15 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 8.2 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 8.25 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 8.31 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 8.46 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 8.55 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 8.58 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 8.51 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 24 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.2 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 13.20 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 13.29 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 13.49 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 13.61 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 13.65 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 13.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 24 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.2 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 13.20 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 13.25 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 13.35 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 13.41 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 13.43 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 13.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 24 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 13.2 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 13.20 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 13.26 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 13.41 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 13.50 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 13.53 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 13.46 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 30 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 16.5 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 16.50 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 16.59 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 16.79 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 16.91 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 16.95 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 16.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 30 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 16.5 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 16.50 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 16.55 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 16.65 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 16.71 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 16.73 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 16.61 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 30 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 16.5 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 16.50 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 16.56 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 16.71 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 16.80 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 16.83 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 16.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 60 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 33.0 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 33.00 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 33.09 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 33.29 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 33.41 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 33.45 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 33.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 60 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 33.0 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 33.00 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 33.05 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 33.15 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 33.21 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 33.23 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 33.11 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Chapter punctuation — 60 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 33.0 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 33.00 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 33.06 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 33.21 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 33.30 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 33.33 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 33.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈0.70 s (11.7% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 5.52 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 5.61 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 5.81 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 5.93 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 5.97 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 5.97 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 6 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 5.5 s, runs ≈0.50 s (8.4% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 5.52 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 5.57 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 5.67 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 5.73 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 5.75 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 5.63 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 6 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 5.5 s, runs ≈0.59 s (9.9% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 5.52 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 5.58 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 5.73 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 5.82 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 5.85 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 5.78 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 15 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.8 s, runs ≈0.70 s (4.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 13.80 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 13.89 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 14.09 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 14.21 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 14.25 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 14.25 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 15 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.8 s, runs ≈0.50 s (3.4% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 13.80 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 13.85 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 13.95 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 14.01 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 14.03 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 13.91 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 15 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 13.8 s, runs ≈0.59 s (4.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 13.80 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 13.86 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 14.01 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 14.10 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 14.13 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 14.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 24 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 22.1 s, runs ≈0.70 s (2.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 22.08 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 22.17 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 22.37 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 22.49 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 22.53 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 22.53 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 24 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 22.1 s, runs ≈0.50 s (2.1% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 22.08 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 22.13 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 22.23 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 22.29 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 22.31 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 22.19 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 24 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 22.1 s, runs ≈0.59 s (2.5% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 22.08 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 22.14 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 22.29 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 22.38 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 22.41 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 22.34 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 30 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.6 s, runs ≈0.70 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 27.60 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 27.69 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 27.89 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 28.01 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 28.05 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 28.05 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 30 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.6 s, runs ≈0.50 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 27.60 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 27.65 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 27.75 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 27.81 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 27.83 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 27.71 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 30 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 27.6 s, runs ≈0.59 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 27.60 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 27.66 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 27.81 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 27.90 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 27.93 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 27.86 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 60 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 55.2 s, runs ≈0.70 s (1.2% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 55.20 s | 89 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 55.29 s | 196 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 55.49 s | 125 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 55.61 s | 39 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 55.65 s | 250 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 55.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 60 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 55.2 s, runs ≈0.50 s (0.8% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 55.20 s | 46 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 55.25 s | 102 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 55.35 s | 65 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 55.41 s | 20 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 55.43 s | 130 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 55.31 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Cursor narration as Lockup (85–100%) — 60 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 55.2 s, runs ≈0.59 s (1.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Enter / wake | 55.20 s | 65 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click point). Ne |
| Hop (travel) | 55.26 s | 142 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed peaks mid-hop |
| Dwell (aim) | 55.41 s | 90 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may pre-highl |
| Click dip | 55.50 s | 28 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 30–60 ms of |
| Consequence hold | 55.53 s | 181 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped 100–400 ms |
| Next beat overlap | 55.46 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Cursor narration

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Cursor narration

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Demo spine: Cursor narration

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Payoff: Cursor narration

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Motif return: Cursor narration

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Lockup: Cursor narration

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Invoicing — Hook: Cursor narration

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Cursor narration

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Demo spine: Cursor narration

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Payoff: Cursor narration

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Motif return: Cursor narration

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Lockup: Cursor narration

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Onboarding — Hook: Cursor narration

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Claim→proof: Cursor narration

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Demo spine: Cursor narration

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Payoff: Cursor narration

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Motif return: Cursor narration

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Lockup: Cursor narration

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Design Tooling — Hook: Cursor narration

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Claim→proof: Cursor narration

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Demo spine: Cursor narration

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Payoff: Cursor narration

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Motif return: Cursor narration

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Lockup: Cursor narration

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Voice Agent — Hook: Cursor narration

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Claim→proof: Cursor narration

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Demo spine: Cursor narration

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Payoff: Cursor narration

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Motif return: Cursor narration

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Lockup: Cursor narration

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Security — Hook: Cursor narration

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Claim→proof: Cursor narration

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Demo spine: Cursor narration

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Payoff: Cursor narration

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Motif return: Cursor narration

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Lockup: Cursor narration

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Analytics — Hook: Cursor narration

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Claim→proof: Cursor narration

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Demo spine: Cursor narration

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Payoff: Cursor narration

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Motif return: Cursor narration

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Lockup: Cursor narration

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Support Inbox — Hook: Cursor narration

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Claim→proof: Cursor narration

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Demo spine: Cursor narration

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Payoff: Cursor narration

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Motif return: Cursor narration

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Lockup: Cursor narration

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Scheduling — Hook: Cursor narration

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Claim→proof: Cursor narration

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Demo spine: Cursor narration

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Payoff: Cursor narration

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Motif return: Cursor narration

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Lockup: Cursor narration

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Docs Collaboration — Hook: Cursor narration

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Claim→proof: Cursor narration

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Demo spine: Cursor narration

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Payoff: Cursor narration

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Motif return: Cursor narration

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Lockup: Cursor narration

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### E-Commerce Ops — Hook: Cursor narration

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Claim→proof: Cursor narration

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Demo spine: Cursor narration

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Payoff: Cursor narration

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Motif return: Cursor narration

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Lockup: Cursor narration

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### Developer Platform — Hook: Cursor narration

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Claim→proof: Cursor narration

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Demo spine: Cursor narration

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Payoff: Cursor narration

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Motif return: Cursor narration

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Lockup: Cursor narration

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Enter / wake | 0 ms | 250 ms | Cursor fades/scales in at a motivated origin (from logo morph, from frame edge, from previous click  |
| Hop (travel) | 250 ms | 550 ms | Bezier path with curvature 1.2–1.6, power2.inOut. Slight arc, never a straight ruler line; speed pea |
| Dwell (aim) | 800 ms | 350 ms | 200–500 ms stillness over target. Dwell is acting: short = confident, long = considering. Target may |
| Click dip | 1150 ms | 110 ms | Scale 1→0.85 in 70–90 ms, back in 100–150 ms; ripple expands 450 ms; UI state change starts within 3 |
| Consequence hold | 1260 ms | 700 ms | Result is read. Cursor either retreats to a neutral park position or begins the next hop overlapped  |
| Hold / read | 1960 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `power2.inOut` t→90% | `power3.inOut` t→90% | `power2.out` t→90% | `power2.in` t→90% | `sine.inOut` t→90% |
| --- | --- | --- | --- | --- | --- |
| 110 ms | 78 ms | 73 ms | 59 ms | 106 ms | 88 ms |
| 250 ms | 177 ms | 166 ms | 134 ms | 241 ms | 199 ms |
| 350 ms | 248 ms | 233 ms | 188 ms | 338 ms | 278 ms |
| 550 ms | 389 ms | 366 ms | 295 ms | 531 ms | 438 ms |
| 700 ms | 496 ms | 466 ms | 375 ms | 676 ms | 557 ms |
| 900 ms | 637 ms | 599 ms | 482 ms | 869 ms | 716 ms |
| 1200 ms | 850 ms | 799 ms | 643 ms | 1159 ms | 955 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `power2.inOut` | none | none | 3.00× | 50% | 71% | general use |
| `power3.inOut` | none | none | 3.99× | 50% | 67% | general use |
| `power2.out` | none | none | 3.00× | 21% | 54% | general use |
| `power2.in` | none | none | 3.00× | 79% | 97% | general use |
| `sine.inOut` | none | none | 1.57× | 50% | 80% | general use |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `power2.inOut` (peak-velocity factor 3.00× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 110 ms | 250 ms | 350 ms | 550 ms | 700 ms | 900 ms |
| --- | --- | --- | --- | --- | --- | --- |
| 80 px | 727 / 2,180 | 320 / 959 | 229 / 685 | 145 / 436 | 114 / 343 | 89 / 266 |
| 200 px | 1,818 / 5,449 | 800 / 2,398 | 571 / 1,713 | 364 / 1,090 | 286 / 856 | 222 / 666 |
| 420 px | 3,818 / 11,443 | 1,680 / 5,035 | 1,200 / 3,596 | 764 / 2,289 | 600 / 1,798 | 467 / 1,399 |
| 760 px | 6,909 / 20,707 | 3,040 / 9,111 | 2,171 / 6,508 | 1,382 / 4,141 | 1,086 / 3,254 | 844 / 2,531 |
| 1200 px | 10,909 / 32,695 | 4,800 / 14,386 | 3,429 / 10,275 | 2,182 / 6,539 | 1,714 / 5,138 | 1,333 / 3,996 |
| 1500 px | 13,636 / 40,868 | 6,000 / 17,982 | 4,286 / 12,844 | 2,727 / 8,174 | 2,143 / 6,422 | 1,667 / 4,995 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 60 ms stagger | 120 ms stagger | 200 ms stagger |
| --- | --- | --- | --- |
| 2 | 60 ms | 120 ms | 200 ms |
| 3 | 120 ms | 240 ms | 400 ms |
| 4 | 180 ms | 360 ms | 600 ms |
| 5 | 240 ms | 480 ms | 800 ms |
| 6 | 300 ms | 600 ms | 1000 ms |
| 7 | 360 ms | 720 ms | 1200 ms |
| 8 | 420 ms | 840 ms | 1400 ms |
| 9 | 480 ms | 960 ms | 1600 ms |
| 10 | 540 ms | 1080 ms | 1800 ms |
| 11 | 600 ms | 1200 ms | 2000 ms |
| 12 | 660 ms | 1320 ms | 2200 ms |
| 13 | 720 ms | 1440 ms | 2400 ms |
| 14 | 780 ms | 1560 ms | 2600 ms |
| 15 | 840 ms | 1680 ms | 2800 ms |
| 16 | 900 ms | 1800 ms | 3000 ms |
| 17 | 960 ms | 1920 ms | 3200 ms |
| 18 | 1020 ms | 2040 ms | 3400 ms |
| 19 | 1080 ms | 2160 ms | 3600 ms |
| 20 | 1140 ms | 2280 ms | 3800 ms |
| 21 | 1200 ms | 2400 ms | 4000 ms |
| 22 | 1260 ms | 2520 ms | 4200 ms |
| 23 | 1320 ms | 2640 ms | 4400 ms |
| 24 | 1380 ms | 2760 ms | 4600 ms |
| 25 | 1440 ms | 2880 ms | 4800 ms |
| 26 | 1500 ms | 3000 ms | 5000 ms |
| 27 | 1560 ms | 3120 ms | 5200 ms |
| 28 | 1620 ms | 3240 ms | 5400 ms |
| 29 | 1680 ms | 3360 ms | 5600 ms |
| 30 | 1740 ms | 3480 ms | 5800 ms |
| 31 | 1800 ms | 3600 ms | 6000 ms |
| 32 | 1860 ms | 3720 ms | 6200 ms |

### C5. Frame conversion for this technique's durations

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 100 ms | 2.4 (2) | 2.5 (2) | 3.0 (3) | 6.0 (6) |
| 110 ms | 2.6 (3) | 2.8 (3) | 3.3 (3) | 6.6 (7) |
| 250 ms | 6.0 (6) | 6.2 (6) | 7.5 (8) | 15.0 (15) |
| 350 ms | 8.4 (8) | 8.8 (9) | 10.5 (10) | 21.0 (21) |
| 550 ms | 13.2 (13) | 13.8 (14) | 16.5 (16) | 33.0 (33) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 700 ms | 16.8 (17) | 17.5 (18) | 21.0 (21) | 42.0 (42) |
| 900 ms | 21.6 (22) | 22.5 (22) | 27.0 (27) | 54.0 (54) |
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1200 ms | 28.8 (29) | 30.0 (30) | 36.0 (36) | 72.0 (72) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |

### C6. Format scaling

Reference Cursor narration: 700 ms / 420 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 700 ms | 420 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 500 ms | 496 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 600 ms | 454 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 560 ms | 470 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 800 ms | 395 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 700 ms Cursor narration beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

| Film length | Beat | Share | Weight | Context |
| --- | --- | --- | --- | --- |
| 6 s | 700 ms | 11.7% of film | supporting beat | 9 such beats would fill the film |
| 10 s | 700 ms | 7.0% of film | supporting beat | 14 such beats would fill the film |
| 15 s | 700 ms | 4.7% of film | punctuation only | 21 such beats would fill the film |
| 24 s | 700 ms | 2.9% of film | punctuation only | 34 such beats would fill the film |
| 30 s | 700 ms | 2.3% of film | punctuation only | 43 such beats would fill the film |
| 45 s | 700 ms | 1.6% of film | punctuation only | 64 such beats would fill the film |
| 60 s | 700 ms | 1.2% of film | punctuation only | 86 such beats would fill the film |
| 90 s | 700 ms | 0.8% of film | punctuation only | 129 such beats would fill the film |

### C8. Easing progress samples

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `power2.inOut` | 0% | 0% | 3% | 11% | 26% | 50% | 74% | 89% | 97% | 100% | 100% | — | 50% | 71% | 3.00× |
| `power3.inOut` | 0% | 0% | 1% | 6% | 20% | 50% | 80% | 94% | 99% | 100% | 100% | — | 50% | 67% | 3.99× |
| `power2.out` | 0% | 27% | 49% | 66% | 78% | 88% | 94% | 97% | 99% | 100% | 100% | — | 21% | 54% | 3.00× |
| `power2.in` | 0% | 0% | 1% | 3% | 6% | 12% | 22% | 34% | 51% | 73% | 100% | — | 79% | 97% | 3.00× |
| `sine.inOut` | -0% | 2% | 10% | 21% | 35% | 50% | 65% | 79% | 90% | 98% | 100% | — | 50% | 80% | 1.57× |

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
| Enter / wake | 0 ms | none or room tone | — |
| Hop (travel) | 250 ms | soft whoosh, peak-aligned | −18 to −12 dBFS peak, short decay |
| Dwell (aim) | 800 ms | none or room tone | — |
| Click dip | 1150 ms | precise click / tick | −18 to −12 dBFS peak, short decay |
| Consequence hold | 1260 ms | silence (hold is sound design) | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Cursor feels robotic | Linear path/easing | Curvature 1.4, power2.inOut, vary dwell. |
| Clicks feel fake | No dip/ripple/sync | Dip 110 ms + consequence ≤60 ms after bottom. |
| Viewer loses cursor | Too small / same colour as UI | 36 px, white with dark outline + soft shadow; accent trail only if brand allows. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `02-kinetic-type.md` · Next: `04-chaos-to-order.md` · Index: `README.md`
