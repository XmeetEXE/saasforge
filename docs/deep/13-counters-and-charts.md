# Deep dive — Counters and charts

*Also called: count-up, chart drama, data as emotion. Part of `docs/deep/`; read `SKILL.md` and `docs/05-timing-easing-ms-specs.md` first. All examples fictional.*

## What it is

Numbers count, bars grow, lines draw and crash and recover — synchronised so the number and the shape tell one story. Data visualisation as narrative: shock fast, relief slow, last digits decelerating into a value the viewer is meant to feel.

## Narrative job

Counters/charts prove scale and change: growth, savings, time returned, revenue recovered. Synced to UI state (chart grows as counter climbs, bubble expands, bar fills) they turn a metric into an event. Unsynced, they are decoration with digits.

## Use it when

- Payoff metrics that are real or clearly labelled illustrative.
- Before/after change: crash fast (~200 ms), recovery slow (~2000 ms).
- Progress proof: 75→100%, records synced, tasks done.

## Avoid it when

- Invented metrics presented as results — label illustrative data, always.
- Counting to a number nobody cares about; counter needs a stake established earlier.
- Chart shapes implying data you do not have (fake granularity).

## Anatomy — phase by phase (millisecond table)

| Phase | Starts | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same easing curve. |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| **Total (typical)** |  | **5400 ms** | Scale phases proportionally for shorter/longer variants; protect holds first. |

## Parameters

| Parameter | Range | Default | Why |
| --- | --- | --- | --- |
| Count duration | 560–2000 ms ease-out | 1400 ms | Longer for larger emotional weight. Steps must shrink: ease-out means early jumps big, final increments single digits. |
| Number formatting | tabular figures, commas, fixed width | mandatory | Proportional digits jitter width; tabular nums + reserved width keep layout still. |
| Sync | counter, chart, bar share one progress value | single tween driver | One progress object drives all: number, line draw (strokeDashoffset), bar scaleY. Separate tweens drift apart. |
| Cliff / recovery | cliff ~200 ms, recovery ~2000 ms | 10:1 ratio | Shock fast, relief slow is emotional physics. Reverse ratio feels wrong even if viewer cannot say why. |
| Digit size | payoff number 120–320 px at 1080p | 180 px | Number is hero; label small. Unit (%, $, hrs) at 40–55% digit size, baseline aligned. |
| Colour | neutral counting, semantic at arrival | green/red only at truth | Counting in green pre-judges; colour arrives with final value. |

## Easing for this technique

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |
| `power2.out` | 0% | 27% | 49% | 66% | 78% | 88% | 94% | 97% | 99% | 100% | 100% | — | 21% | 54% | 3.00× |
| `power2.in` | 0% | 0% | 1% | 3% | 6% | 12% | 22% | 34% | 51% | 73% | 100% | — | 79% | 97% | 3.00× |
| `sine.inOut` | -0% | 2% | 10% | 21% | 35% | 50% | 65% | 79% | 90% | 98% | 100% | — | 50% | 80% | 1.57× |

## GSAP implementation

```js
// One progress driver: counter + chart + bar stay synced.
// Illustrative data must be labelled as such in the film.
function counterChart(tl, els, target, at) {
  const state = { p: 0 };
  const line = els.line, len = line.getTotalLength();
  line.style.strokeDasharray = len;
  tl.to(state, { p: 1, duration: 1.6, ease: "expo.out", at,
    onUpdate() {
      const v = Math.round(target * state.p);
      els.number.textContent = v.toLocaleString("en-US");
      line.style.strokeDashoffset = len * (1 - state.p);
      els.bar.style.transform = `scaleY(${state.p})`;
      els.dot.style.offsetDistance = `${state.p * 100}%`;
    } }, at)
    .to(els.number, { color: "var(--success)", scale: 1.04,
        duration: 0.25, ease: "power2.out" }, at + 1.6)
    .to(els.number, { scale: 1, duration: 0.3 }, at + 1.85);
}
```

Implementation notes: author on a single GSAP timeline with absolute position parameters so beats overlap deliberately; drive synced elements from one progress object; prefer transform/opacity/filter over layout properties except where the technique is explicitly about size (morph, selection box) — there, animate width/height/borderRadius and accept the layout cost on one element only. Seek-test the timeline at every phase boundary before rendering.

## Variants

| Variant | What changes | When |
| --- | --- | --- |
| Crash/recovery | Line cliffs 200 ms red, recovers 2000 ms to above start; counter follows both ways. | See scenario library (Appendix B) for category fits |
| Avatar wall counter | Avatars populate wall as counter climbs: number becomes people. | See scenario library (Appendix B) for category fits |
| Bubble growth | Circle area (not radius) proportional to value; counter inside bubble. | See scenario library (Appendix B) for category fits |
| Bar race | Bars grow stagger 150 ms, winner bar accent, others grey; values append at bar ends. | See scenario library (Appendix B) for category fits |
| Progress ring | Ring fills to 100%, centre % counts, tick morph at completion (status-thread cousin). | See scenario library (Appendix B) for category fits |

## Mistakes that kill it

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Linear counting | Constant increments = slot machine / loading. | Ease-out; last digits slow visibly. |
| Unsynced chart and number | Two tweens, two easings; eye catches drift. | Single progress driver for all elements. |
| Jittering digits | Proportional figures change width. | Tabular nums, fixed-width container. |
| Fake precision | Counting to 1,284,392 implies measurement you do not have. | Round illustrative values; label them. |
| No hold on final value | Number arrives and exits; payoff unregistered. | ≥1000 ms hold with label. |

## Fictional worked examples

- **Ledgerly (fictional):** Revenue line cliffs in 200 ms (missed invoices), recovers over 2000 ms past start as approvals tick; counter synced, labelled illustrative.
- **Nimbus (fictional):** 0→12 tasks counter ease-out 1200 ms as cards check into Today column; final '12 done' pill holds.
- **Fernway (fictional):** Progress 75→100% over 1600 ms expo.out, ring fills, tick morph, confetti once — completion as event.

## Appendix A — Worked beat sheets by context, runtime and format

Each sheet places this technique inside a complete film skeleton. Times are start offsets for the technique beat; anatomy phases scale proportionally from the base 1400 ms. Use as a planning starting point, then adjust to the actual headline length and UI complexity — reading time always wins over arithmetic.

### Counters and charts as Hook (0–15%) — 6 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.21 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.57 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.62 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 1.14 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 1.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Hook (0–15%) — 6 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈1.01 s (16.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.11 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.30 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.32 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 0.59 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 0.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Hook (0–15%) — 6 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈1.19 s (19.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.15 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.41 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.45 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 0.82 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 0.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Hook (0–15%) — 15 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈1.40 s (9.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.21 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.57 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.62 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 1.14 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 1.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Hook (0–15%) — 15 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈1.01 s (6.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.11 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.30 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.32 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 0.59 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 0.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Hook (0–15%) — 15 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈1.19 s (7.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.15 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.41 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.45 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 0.82 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 0.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Hook (0–15%) — 24 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈1.40 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.21 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.57 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.62 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 1.14 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 1.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Hook (0–15%) — 24 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈1.01 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.11 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.30 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.32 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 0.59 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 0.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Hook (0–15%) — 24 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈1.19 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.15 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.41 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.45 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 0.82 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 0.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Hook (0–15%) — 30 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈1.40 s (4.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.21 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.57 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.62 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 1.14 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 1.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Hook (0–15%) — 30 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈1.01 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.11 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.30 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.32 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 0.59 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 0.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Hook (0–15%) — 30 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈1.19 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.15 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.41 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.45 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 0.82 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 0.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Hook (0–15%) — 60 s film, 16:9 1920×1080

Narrative job: recognition + curiosity. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.0 s, runs ≈1.40 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.21 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.57 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.62 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 1.14 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 1.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Hook (0–15%) — 60 s film, 9:16 1080×1920

Narrative job: recognition + curiosity. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.0 s, runs ≈1.01 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.11 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.30 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.32 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 0.59 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 0.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Hook (0–15%) — 60 s film, 1:1 1080×1080

Narrative job: recognition + curiosity. Format note: feed square. Technique beat starts at 0.0 s, runs ≈1.19 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.00 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 0.15 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 0.41 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 0.45 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 0.82 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 0.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 6 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 0.9 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.90 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 1.11 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 1.47 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 1.52 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 2.04 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 2.05 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 6 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 0.9 s, runs ≈1.01 s (16.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.90 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 1.01 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 1.20 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 1.22 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 1.49 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 1.38 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 6 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 0.9 s, runs ≈1.19 s (19.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 0.90 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 1.05 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 1.31 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 1.35 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 1.72 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 1.66 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 15 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.2 s, runs ≈1.40 s (9.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 2.25 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 2.46 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 2.82 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2.87 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 3.39 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 3.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 15 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.2 s, runs ≈1.01 s (6.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 2.25 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 2.36 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 2.55 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2.57 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 2.84 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 2.73 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 15 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 2.2 s, runs ≈1.19 s (7.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 2.25 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 2.40 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 2.66 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2.70 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 3.07 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 3.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 24 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.6 s, runs ≈1.40 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 3.60 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 3.81 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 4.17 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 4.22 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4.74 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 4.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 24 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.6 s, runs ≈1.01 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 3.60 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 3.71 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 3.90 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 3.92 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4.19 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 4.08 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 24 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 3.6 s, runs ≈1.19 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 3.60 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 3.75 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 4.01 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 4.05 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4.42 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 4.36 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 30 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.5 s, runs ≈1.40 s (4.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 4.50 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 4.71 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 5.07 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 5.12 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 5.64 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 5.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 30 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.5 s, runs ≈1.01 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 4.50 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 4.61 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 4.80 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 4.82 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 5.09 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 4.98 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 30 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 4.5 s, runs ≈1.19 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 4.50 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 4.65 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 4.91 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 4.95 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 5.32 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 5.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 60 s film, 16:9 1920×1080

Narrative job: promise stated. Format note: landscape hero / YouTube / landing page. Technique beat starts at 9.0 s, runs ≈1.40 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 9.00 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 9.21 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 9.57 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 9.62 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 10.14 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 10.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 60 s film, 9:16 1080×1920

Narrative job: promise stated. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 9.0 s, runs ≈1.01 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 9.00 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 9.11 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 9.30 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 9.32 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 9.59 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 9.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Claim beat — 60 s film, 1:1 1080×1080

Narrative job: promise stated. Format note: feed square. Technique beat starts at 9.0 s, runs ≈1.19 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 9.00 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 9.15 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 9.41 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 9.45 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 9.82 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 9.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 6 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 1.5 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 1.50 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 1.71 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 2.07 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2.12 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 2.64 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 2.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 6 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 1.5 s, runs ≈1.01 s (16.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 1.50 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 1.61 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 1.80 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 1.82 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 2.09 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 1.98 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 6 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 1.5 s, runs ≈1.19 s (19.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 1.50 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 1.65 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 1.91 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 1.95 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 2.32 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 2.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 15 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.8 s, runs ≈1.40 s (9.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 3.75 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 3.96 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 4.32 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 4.37 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4.89 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 4.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 15 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.8 s, runs ≈1.01 s (6.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 3.75 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 3.86 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 4.05 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 4.07 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4.34 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 4.23 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 15 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 3.8 s, runs ≈1.19 s (7.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 3.75 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 3.90 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 4.16 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 4.20 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4.57 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 4.51 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 24 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.0 s, runs ≈1.40 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 6.00 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 6.21 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 6.57 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 6.62 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 7.14 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 7.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 24 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.0 s, runs ≈1.01 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 6.00 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 6.11 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 6.30 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 6.32 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 6.59 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 6.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 24 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 6.0 s, runs ≈1.19 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 6.00 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 6.15 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 6.41 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 6.45 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 6.82 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 6.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 30 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 7.5 s, runs ≈1.40 s (4.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 7.50 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 7.71 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 8.07 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 8.12 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 8.64 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 8.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 30 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 7.5 s, runs ≈1.01 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 7.50 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 7.61 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 7.80 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 7.82 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 8.09 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 7.98 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 30 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 7.5 s, runs ≈1.19 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 7.50 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 7.65 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 7.91 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 7.95 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 8.32 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 8.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 60 s film, 16:9 1920×1080

Narrative job: mechanism arrives. Format note: landscape hero / YouTube / landing page. Technique beat starts at 15.0 s, runs ≈1.40 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 15.00 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 15.21 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 15.57 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 15.62 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 16.14 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 16.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 60 s film, 9:16 1080×1920

Narrative job: mechanism arrives. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 15.0 s, runs ≈1.01 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 15.00 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 15.11 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 15.30 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 15.32 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 15.59 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 15.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Product entry (~25%) — 60 s film, 1:1 1080×1080

Narrative job: mechanism arrives. Format note: feed square. Technique beat starts at 15.0 s, runs ≈1.19 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 15.00 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 15.15 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 15.41 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 15.45 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 15.82 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 15.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 6 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 2.7 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 2.70 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 2.91 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 3.27 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 3.32 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 3.84 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 3.85 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 6 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 2.7 s, runs ≈1.01 s (16.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 2.70 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 2.81 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 3.00 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 3.02 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 3.29 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 3.18 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 6 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 2.7 s, runs ≈1.19 s (19.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 2.70 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 2.85 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 3.11 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 3.15 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 3.52 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 3.46 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 15 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 6.8 s, runs ≈1.40 s (9.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 6.75 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 6.96 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 7.32 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 7.37 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 7.89 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 7.90 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 15 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 6.8 s, runs ≈1.01 s (6.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 6.75 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 6.86 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 7.05 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 7.07 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 7.34 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 7.23 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 15 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 6.8 s, runs ≈1.19 s (7.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 6.75 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 6.90 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 7.16 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 7.20 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 7.57 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 7.51 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 24 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈1.40 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 10.80 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 11.01 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 11.37 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 11.42 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 11.94 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 11.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 24 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈1.01 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 10.80 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 10.91 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 11.10 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 11.12 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 11.39 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 11.28 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 24 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 10.8 s, runs ≈1.19 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 10.80 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 10.95 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 11.21 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 11.25 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 11.62 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 11.56 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 30 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.5 s, runs ≈1.40 s (4.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 13.50 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 13.71 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 14.07 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 14.12 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 14.64 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 14.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 30 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.5 s, runs ≈1.01 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 13.50 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 13.61 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 13.80 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 13.82 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 14.09 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 13.98 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 30 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 13.5 s, runs ≈1.19 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 13.50 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 13.65 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 13.91 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 13.95 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 14.32 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 14.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 60 s film, 16:9 1920×1080

Narrative job: one complete use case. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.0 s, runs ≈1.40 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 27.00 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 27.21 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 27.57 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 27.62 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 28.14 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 28.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 60 s film, 9:16 1080×1920

Narrative job: one complete use case. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.0 s, runs ≈1.01 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 27.00 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 27.11 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 27.30 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 27.32 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 27.59 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 27.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Demo story (30–70%) — 60 s film, 1:1 1080×1080

Narrative job: one complete use case. Format note: feed square. Technique beat starts at 27.0 s, runs ≈1.19 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 27.00 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 27.15 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 27.41 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 27.45 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 27.82 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 27.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 6 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.3 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 4.32 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 4.53 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 4.89 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 4.94 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 5.46 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 5.47 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 6 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.3 s, runs ≈1.01 s (16.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 4.32 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 4.43 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 4.62 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 4.64 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4.91 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 4.80 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 6 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 4.3 s, runs ≈1.19 s (19.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 4.32 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 4.47 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 4.73 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 4.77 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 5.14 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 5.08 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 15 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 10.8 s, runs ≈1.40 s (9.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 10.80 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 11.01 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 11.37 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 11.42 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 11.94 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 11.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 15 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 10.8 s, runs ≈1.01 s (6.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 10.80 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 10.91 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 11.10 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 11.12 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 11.39 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 11.28 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 15 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 10.8 s, runs ≈1.19 s (7.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 10.80 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 10.95 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 11.21 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 11.25 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 11.62 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 11.56 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 24 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 17.3 s, runs ≈1.40 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 17.28 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 17.49 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 17.85 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 17.90 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 18.42 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 18.43 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 24 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 17.3 s, runs ≈1.01 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 17.28 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 17.39 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 17.58 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 17.60 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 17.87 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 17.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 24 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 17.3 s, runs ≈1.19 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 17.28 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 17.43 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 17.69 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 17.73 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 18.10 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 18.04 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 30 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 21.6 s, runs ≈1.40 s (4.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 21.60 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 21.81 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 22.17 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 22.22 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 22.74 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 22.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 30 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 21.6 s, runs ≈1.01 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 21.60 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 21.71 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 21.90 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 21.92 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 22.19 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 22.08 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 30 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 21.6 s, runs ≈1.19 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 21.60 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 21.75 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 22.01 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 22.05 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 22.42 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 22.36 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 60 s film, 16:9 1920×1080

Narrative job: claim becomes UI state. Format note: landscape hero / YouTube / landing page. Technique beat starts at 43.2 s, runs ≈1.40 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 43.20 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 43.41 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 43.77 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 43.82 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 44.34 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 44.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 60 s film, 9:16 1080×1920

Narrative job: claim becomes UI state. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 43.2 s, runs ≈1.01 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 43.20 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 43.31 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 43.50 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 43.52 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 43.79 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 43.68 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Proof beat — 60 s film, 1:1 1080×1080

Narrative job: claim becomes UI state. Format note: feed square. Technique beat starts at 43.2 s, runs ≈1.19 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 43.20 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 43.35 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 43.61 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 43.65 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 44.02 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 43.96 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 6 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 4.8 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 4.80 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 5.01 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 5.37 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 5.42 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 5.94 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 5.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 6 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 4.8 s, runs ≈1.01 s (16.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 4.80 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 4.91 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 5.10 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 5.12 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 5.39 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 5.28 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 6 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 4.8 s, runs ≈1.19 s (19.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 4.80 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 4.95 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 5.21 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 5.25 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 5.62 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 5.56 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 15 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 12.0 s, runs ≈1.40 s (9.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 12.00 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 12.21 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 12.57 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 12.62 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 13.14 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 13.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 15 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 12.0 s, runs ≈1.01 s (6.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 12.00 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 12.11 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 12.30 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 12.32 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 12.59 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 12.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 15 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 12.0 s, runs ≈1.19 s (7.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 12.00 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 12.15 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 12.41 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 12.45 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 12.82 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 12.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 24 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 19.2 s, runs ≈1.40 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 19.20 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 19.41 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 19.77 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 19.82 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 20.34 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 20.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 24 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 19.2 s, runs ≈1.01 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 19.20 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 19.31 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 19.50 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 19.52 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 19.79 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 19.68 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 24 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 19.2 s, runs ≈1.19 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 19.20 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 19.35 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 19.61 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 19.65 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 20.02 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 19.96 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 30 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 24.0 s, runs ≈1.40 s (4.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 24.00 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 24.21 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 24.57 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 24.62 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 25.14 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 25.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 30 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 24.0 s, runs ≈1.01 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 24.00 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 24.11 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 24.30 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 24.32 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 24.59 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 24.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 30 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 24.0 s, runs ≈1.19 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 24.00 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 24.15 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 24.41 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 24.45 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 24.82 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 24.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 60 s film, 16:9 1920×1080

Narrative job: relief / result held. Format note: landscape hero / YouTube / landing page. Technique beat starts at 48.0 s, runs ≈1.40 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 48.00 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 48.21 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 48.57 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 48.62 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 49.14 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 49.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 60 s film, 9:16 1080×1920

Narrative job: relief / result held. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 48.0 s, runs ≈1.01 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 48.00 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 48.11 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 48.30 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 48.32 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 48.59 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 48.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Payoff (70–85%) — 60 s film, 1:1 1080×1080

Narrative job: relief / result held. Format note: feed square. Technique beat starts at 48.0 s, runs ≈1.19 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 48.00 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 48.15 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 48.41 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 48.45 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 48.82 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 48.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 6 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 3.3 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 3.30 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 3.51 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 3.87 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 3.92 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4.44 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 4.45 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 6 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 3.3 s, runs ≈1.01 s (16.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 3.30 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 3.41 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 3.60 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 3.62 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 3.89 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 3.78 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 6 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 3.3 s, runs ≈1.19 s (19.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 3.30 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 3.45 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 3.71 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 3.75 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4.12 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 4.06 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 15 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 8.2 s, runs ≈1.40 s (9.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 8.25 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 8.46 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 8.82 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 8.87 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 9.39 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 9.40 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 15 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 8.2 s, runs ≈1.01 s (6.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 8.25 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 8.36 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 8.55 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 8.57 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 8.84 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 8.73 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 15 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 8.2 s, runs ≈1.19 s (7.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 8.25 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 8.40 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 8.66 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 8.70 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 9.07 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 9.01 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 24 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.2 s, runs ≈1.40 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 13.20 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 13.41 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 13.77 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 13.82 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 14.34 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 14.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 24 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.2 s, runs ≈1.01 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 13.20 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 13.31 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 13.50 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 13.52 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 13.79 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 13.68 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 24 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 13.2 s, runs ≈1.19 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 13.20 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 13.35 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 13.61 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 13.65 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 14.02 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 13.96 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 30 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 16.5 s, runs ≈1.40 s (4.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 16.50 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 16.71 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 17.07 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 17.12 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 17.64 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 17.65 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 30 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 16.5 s, runs ≈1.01 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 16.50 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 16.61 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 16.80 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 16.82 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 17.09 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 16.98 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 30 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 16.5 s, runs ≈1.19 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 16.50 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 16.65 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 16.91 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 16.95 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 17.32 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 17.26 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 60 s film, 16:9 1920×1080

Narrative job: attention reset. Format note: landscape hero / YouTube / landing page. Technique beat starts at 33.0 s, runs ≈1.40 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 33.00 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 33.21 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 33.57 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 33.62 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 34.14 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 34.15 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 60 s film, 9:16 1080×1920

Narrative job: attention reset. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 33.0 s, runs ≈1.01 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 33.00 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 33.11 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 33.30 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 33.32 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 33.59 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 33.48 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Chapter punctuation — 60 s film, 1:1 1080×1080

Narrative job: attention reset. Format note: feed square. Technique beat starts at 33.0 s, runs ≈1.19 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 33.00 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 33.15 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 33.41 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 33.45 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 33.82 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 33.76 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 6 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 5.5 s, runs ≈1.40 s (23.3% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 5.52 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 5.73 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 6.09 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 6.14 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 6.66 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 6.67 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 6 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 5.5 s, runs ≈1.01 s (16.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 5.52 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 5.63 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 5.82 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 5.84 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 6.11 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 6.00 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 6 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 5.5 s, runs ≈1.19 s (19.8% of runtime). In a film this short the beat is the argument — strip everything else.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 5.52 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 5.67 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 5.93 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 5.97 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 6.34 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 6.28 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 15 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 13.8 s, runs ≈1.40 s (9.3% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 13.80 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 14.01 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 14.37 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 14.42 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 14.94 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 14.95 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 15 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 13.8 s, runs ≈1.01 s (6.7% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 13.80 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 13.91 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 14.10 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 14.12 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 14.39 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 14.28 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 15 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 13.8 s, runs ≈1.19 s (7.9% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 13.80 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 13.95 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 14.21 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 14.25 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 14.62 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 14.56 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 24 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 22.1 s, runs ≈1.40 s (5.8% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 22.08 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 22.29 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 22.65 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 22.70 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 23.22 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 23.23 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 24 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 22.1 s, runs ≈1.01 s (4.2% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 22.08 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 22.19 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 22.38 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 22.40 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 22.67 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 22.56 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 24 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 22.1 s, runs ≈1.19 s (5.0% of runtime). One spike, one hold; overlap next beat 100–400 ms early.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 22.08 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 22.23 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 22.49 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 22.53 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 22.90 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 22.84 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 30 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 27.6 s, runs ≈1.40 s (4.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 27.60 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 27.81 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 28.17 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 28.22 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 28.74 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 28.75 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 30 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 27.6 s, runs ≈1.01 s (3.4% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 27.60 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 27.71 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 27.90 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 27.92 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 28.19 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 28.08 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 30 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 27.6 s, runs ≈1.19 s (4.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 27.60 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 27.75 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 28.01 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 28.05 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 28.42 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 28.36 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 60 s film, 16:9 1920×1080

Narrative job: quiet brand, longest hold. Format note: landscape hero / YouTube / landing page. Technique beat starts at 55.2 s, runs ≈1.40 s (2.3% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 55.20 s | 207 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 55.41 s | 363 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 55.77 s | 52 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 55.82 s | 519 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 56.34 s | 259 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 56.35 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 60 s film, 9:16 1080×1920

Narrative job: quiet brand, longest hold. Format note: vertical short-form, safe zones top/bottom. Technique beat starts at 55.2 s, runs ≈1.01 s (1.7% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 55.20 s | 108 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 55.31 s | 188 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 55.50 s | 27 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 55.52 s | 269 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 55.79 s | 134 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 55.68 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

### Counters and charts as Lockup (85–100%) — 60 s film, 1:1 1080×1080

Narrative job: quiet brand, longest hold. Format note: feed square. Technique beat starts at 55.2 s, runs ≈1.19 s (2.0% of runtime). Surround with quieter beats; spike-and-hold needs contrast.

| Phase | Starts | Duration | What happens |
| --- | --- | --- | --- |
| Stake established | 55.20 s | 150 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 55.35 s | 262 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows with same e |
| Shock or arrival | 55.61 s | 37 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 55.65 s | 375 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 56.02 s | 187 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Next beat overlap | 55.96 s | 250 ms early | Incoming element starts before this beat fully settles; frame never empty. |

## Appendix B — Fictional scenario library

Twelve fictional product categories × the narrative jobs this technique can carry. All products, metrics and UI states are invented for illustration; in real work every state must come from the actual product and illustrative data must be labelled.

### Task Management — Hook: Counters and charts

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Claim→proof: Counters and charts

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Demo spine: Counters and charts

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Payoff: Counters and charts

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Motif return: Counters and charts

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Task Management — Lockup: Counters and charts

Pain: scattered to-dos. Order: one prioritised list. Proof state: tasks checked. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'tasks checked'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'tasks checked' before anything else moves. |

### Invoicing — Hook: Counters and charts

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Claim→proof: Counters and charts

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Demo spine: Counters and charts

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Payoff: Counters and charts

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Motif return: Counters and charts

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Invoicing — Lockup: Counters and charts

Pain: unpaid invoice pile. Order: approved payment. Proof state: invoice marked paid. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'invoice marked paid'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'invoice marked paid' before anything else moves. |

### Onboarding — Hook: Counters and charts

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Claim→proof: Counters and charts

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Demo spine: Counters and charts

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Payoff: Counters and charts

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Motif return: Counters and charts

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Onboarding — Lockup: Counters and charts

Pain: five-tool setup maze. Order: guided checklist. Proof state: new hire ready. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'new hire ready'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'new hire ready' before anything else moves. |

### Design Tooling — Hook: Counters and charts

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Claim→proof: Counters and charts

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Demo spine: Counters and charts

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Payoff: Counters and charts

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Motif return: Counters and charts

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Design Tooling — Lockup: Counters and charts

Pain: misaligned mockups. Order: snapped layout. Proof state: file exported. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'file exported'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'file exported' before anything else moves. |

### Voice Agent — Hook: Counters and charts

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Claim→proof: Counters and charts

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Demo spine: Counters and charts

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Payoff: Counters and charts

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Motif return: Counters and charts

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Voice Agent — Lockup: Counters and charts

Pain: missed calls. Order: answered conversation. Proof state: booking confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'booking confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'booking confirmed' before anything else moves. |

### Security — Hook: Counters and charts

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Claim→proof: Counters and charts

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Demo spine: Counters and charts

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Payoff: Counters and charts

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Motif return: Counters and charts

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Security — Lockup: Counters and charts

Pain: exposed records. Order: redacted + authorised view. Proof state: access granted safely. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'access granted safely'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'access granted safely' before anything else moves. |

### Analytics — Hook: Counters and charts

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Claim→proof: Counters and charts

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Demo spine: Counters and charts

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Payoff: Counters and charts

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Motif return: Counters and charts

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Analytics — Lockup: Counters and charts

Pain: flat dashboard. Order: cliff diagnosed, recovery tracked. Proof state: metric recovered. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'metric recovered'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'metric recovered' before anything else moves. |

### Support Inbox — Hook: Counters and charts

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Claim→proof: Counters and charts

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Demo spine: Counters and charts

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Payoff: Counters and charts

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Motif return: Counters and charts

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Support Inbox — Lockup: Counters and charts

Pain: ticket flood. Order: triaged queue. Proof state: ticket resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'ticket resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'ticket resolved' before anything else moves. |

### Scheduling — Hook: Counters and charts

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Claim→proof: Counters and charts

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Demo spine: Counters and charts

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Payoff: Counters and charts

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Motif return: Counters and charts

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Scheduling — Lockup: Counters and charts

Pain: calendar chaos. Order: one booked slot. Proof state: meeting confirmed. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'meeting confirmed'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'meeting confirmed' before anything else moves. |

### Docs Collaboration — Hook: Counters and charts

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Claim→proof: Counters and charts

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Demo spine: Counters and charts

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Payoff: Counters and charts

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Motif return: Counters and charts

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### Docs Collaboration — Lockup: Counters and charts

Pain: version sprawl. Order: single live document. Proof state: comment resolved. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'comment resolved'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'comment resolved' before anything else moves. |

### E-Commerce Ops — Hook: Counters and charts

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Claim→proof: Counters and charts

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Demo spine: Counters and charts

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Payoff: Counters and charts

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Motif return: Counters and charts

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### E-Commerce Ops — Lockup: Counters and charts

Pain: order backlog. Order: fulfilled queue. Proof state: order shipped. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'order shipped'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'order shipped' before anything else moves. |

### Developer Platform — Hook: Counters and charts

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to open on the pain, technique creates recognition in under 3 s. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Claim→proof: Counters and charts

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to headline claims, technique immediately proves in UI. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Demo spine: Counters and charts

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique carries the one complete use case. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Payoff: Counters and charts

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique delivers relief/result and holds it. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Motif return: Counters and charts

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique returns smaller/faster as brand motif. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

### Developer Platform — Lockup: Counters and charts

Pain: failing pipeline. Order: green build. Proof state: deploy live. Here the technique's job is to technique resolves into logo/wordmark and rests. Protagonist continuity is mandatory: the object the viewer met in the pain state is the object that reaches 'deploy live'. One accent colour throughout; semantic colour only at the proof moment. Sound: one cue on the technique's peak, one on arrival, silence in the hold.

| Phase | Offset | Duration | Direction |
| --- | --- | --- | --- |
| Stake established | 0 ms | 800 ms | Context first: what the number means, what bad looks like. Counter without stake is arithmetic. |
| Count / draw | 800 ms | 1400 ms | Counter ease-out 560–2000 ms, steps shrink; chart line draws 1500–2000 ms synced; bar/bubble grows w |
| Shock or arrival | 2200 ms | 200 ms | Cliff drop ~200 ms (shock fast) or final digit lands with tick + colour arrival. |
| Recovery / settle | 2400 ms | 2000 ms | Recovery line climbs ~2000 ms ease-out; counter decelerates, last digits slow, final value holds. |
| Meaning hold | 4400 ms | 1000 ms | Final number + label held; small type explains, giant number emotes. Hold ≥1000 ms. |
| Hold / read | 5400 ms | 600–1400 ms | Viewer registers 'deploy live' before anything else moves. |

## Appendix C — Parameter sweeps and computed matrices

### C1. Duration × easing: perceived arrival

Perceived arrival = time to 90% of travel. Two tweens with identical duration feel different lengths; schedule holds from perceived arrival, not nominal end.

| Duration | `expo.out` t→90% | `power3.out` t→90% | `power2.out` t→90% | `power2.in` t→90% | `sine.inOut` t→90% |
| --- | --- | --- | --- | --- | --- |
| 200 ms | 66 ms | 88 ms | 107 ms | 193 ms | 159 ms |
| 560 ms | 186 ms | 245 ms | 300 ms | 541 ms | 445 ms |
| 1000 ms | 332 ms | 438 ms | 536 ms | 966 ms | 796 ms |
| 1400 ms | 466 ms | 613 ms | 750 ms | 1352 ms | 1114 ms |
| 2000 ms | 665 ms | 876 ms | 1072 ms | 1931 ms | 1591 ms |
| 3000 ms | 998 ms | 1314 ms | 1608 ms | 2896 ms | 2386 ms |

### C2. Duration × easing: overshoot and peak velocity

| Easing | Overshoot | Undershoot | Peak velocity | t→50% | t→90% | Guidance |
| --- | --- | --- | --- | --- | --- | --- |
| `expo.out` | none | none | 6.92× | 10% | 33% | general use |
| `power3.out` | none | none | 4.00× | 16% | 44% | general use |
| `power2.out` | none | none | 3.00× | 21% | 54% | general use |
| `power2.in` | none | none | 3.00× | 79% | 97% | general use |
| `sine.inOut` | none | none | 1.57× | 50% | 80% | general use |

### C3. Distance × duration velocity (px/s, average / peak)

Average / peak velocity in px·s⁻¹ at 1920×1080 reference, easing `expo.out` (peak-velocity factor 6.92× average). Peak velocity predicts blur need and whether text stays legible mid-move: above ~2,500 px/s body text is unreadable in flight and must be treated as texture, not information; above ~6,000 px/s even large display type reads as a streak and needs directional blur to avoid strobing at 24/25 fps.

| Distance | 200 ms | 560 ms | 1000 ms | 1400 ms | 2000 ms | 3000 ms |
| --- | --- | --- | --- | --- | --- | --- |
| 100 px | 500 / 3,460 | 179 / 1,236 | 100 / 692 | 71 / 494 | 50 / 346 | 33 / 231 |
| 240 px | 1,200 / 8,303 | 429 / 2,965 | 240 / 1,661 | 171 / 1,186 | 120 / 830 | 80 / 554 |
| 480 px | 2,400 / 16,607 | 857 / 5,931 | 480 / 3,321 | 343 / 2,372 | 240 / 1,661 | 160 / 1,107 |

### C4. Stagger completion matrix

Total stagger span = (n − 1) × stagger. Add the single-element settle duration to get the full beat length. Budget rule: stagger span should rarely exceed the settle duration itself, or the first element is finished and waiting while the last has not started — the eye reads that as two separate events, not one gesture.

| Elements n | 100 ms stagger | 200 ms stagger | 300 ms stagger |
| --- | --- | --- | --- |
| 2 | 100 ms | 200 ms | 300 ms |
| 3 | 200 ms | 400 ms | 600 ms |
| 4 | 300 ms | 600 ms | 900 ms |
| 5 | 400 ms | 800 ms | 1200 ms |
| 6 | 500 ms | 1000 ms | 1500 ms |
| 7 | 600 ms | 1200 ms | 1800 ms |
| 8 | 700 ms | 1400 ms | 2100 ms |
| 9 | 800 ms | 1600 ms | 2400 ms |
| 10 | 900 ms | 1800 ms | 2700 ms |
| 11 | 1000 ms | 2000 ms | 3000 ms |
| 12 | 1100 ms | 2200 ms | 3300 ms |
| 13 | 1200 ms | 2400 ms | 3600 ms |
| 14 | 1300 ms | 2600 ms | 3900 ms |
| 15 | 1400 ms | 2800 ms | 4200 ms |
| 16 | 1500 ms | 3000 ms | 4500 ms |
| 17 | 1600 ms | 3200 ms | 4800 ms |
| 18 | 1700 ms | 3400 ms | 5100 ms |
| 19 | 1800 ms | 3600 ms | 5400 ms |
| 20 | 1900 ms | 3800 ms | 5700 ms |
| 21 | 2000 ms | 4000 ms | 6000 ms |
| 22 | 2100 ms | 4200 ms | 6300 ms |
| 23 | 2200 ms | 4400 ms | 6600 ms |
| 24 | 2300 ms | 4600 ms | 6900 ms |
| 25 | 2400 ms | 4800 ms | 7200 ms |
| 26 | 2500 ms | 5000 ms | 7500 ms |
| 27 | 2600 ms | 5200 ms | 7800 ms |
| 28 | 2700 ms | 5400 ms | 8100 ms |
| 29 | 2800 ms | 5600 ms | 8400 ms |
| 30 | 2900 ms | 5800 ms | 8700 ms |
| 31 | 3000 ms | 6000 ms | 9000 ms |
| 32 | 3100 ms | 6200 ms | 9300 ms |

### C5. Frame conversion for this technique's durations

Frames = ms × fps / 1000. Values show exact frames (rounded frame count). Author at the delivery fps: a 270 ms whip is 6.5 frames at 24 fps but 16.2 at 60 fps — the same millisecond spec is a different number of drawn positions, which is why fast moves look steppier at 24 fps and need motion blur or a slightly longer duration there.

| Duration | 24 fps | 25 fps | 30 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 100 ms | 2.4 (2) | 2.5 (2) | 3.0 (3) | 6.0 (6) |
| 200 ms | 4.8 (5) | 5.0 (5) | 6.0 (6) | 12.0 (12) |
| 250 ms | 6.0 (6) | 6.2 (6) | 7.5 (8) | 15.0 (15) |
| 560 ms | 13.4 (13) | 14.0 (14) | 16.8 (17) | 33.6 (34) |
| 600 ms | 14.4 (14) | 15.0 (15) | 18.0 (18) | 36.0 (36) |
| 800 ms | 19.2 (19) | 20.0 (20) | 24.0 (24) | 48.0 (48) |
| 1000 ms | 24.0 (24) | 25.0 (25) | 30.0 (30) | 60.0 (60) |
| 1400 ms | 33.6 (34) | 35.0 (35) | 42.0 (42) | 84.0 (84) |
| 1500 ms | 36.0 (36) | 37.5 (38) | 45.0 (45) | 90.0 (90) |
| 2000 ms | 48.0 (48) | 50.0 (50) | 60.0 (60) | 120.0 (120) |
| 3000 ms | 72.0 (72) | 75.0 (75) | 90.0 (90) | 180.0 (180) |

### C6. Format scaling

Reference Counters and charts: 1400 ms / 240 px at 16:9. Vertical formats get shorter travel distances but larger type relative to frame width, so durations shrink while sizes grow. These are starting multipliers — verify legibility at delivery size on a phone held at arm's length, not on a desktop monitor.

| Format | Use | Duration | Size/travel | Note |
| --- | --- | --- | --- | --- |
| 16:9 1920×1080 | landscape hero / YouTube / landing page | 1400 ms | 240 px | scale hierarchy, keep safe margins ≥5% |
| 9:16 1080×1920 | vertical short-form, safe zones top/bottom | 1010 ms | 283 px | recompose, do not centre-crop |
| 1:1 1080×1080 | feed square | 1190 ms | 259 px | scale hierarchy, keep safe margins ≥5% |
| 4:5 1080×1350 | feed portrait | 1120 ms | 269 px | scale hierarchy, keep safe margins ≥5% |
| 21:9 2560×1080 | cinematic banner / conference screen | 1610 ms | 226 px | scale hierarchy, keep safe margins ≥5% |

### C7. Runtime weight

A 1400 ms Counters and charts beat weighed against total runtime. In a 6 s cut the same gesture is the film; in a 90 s film it is a comma. Scale the gesture, or repeat it as a motif, so its narrative weight matches the runtime.

| Film length | Beat | Share | Weight | Context |
| --- | --- | --- | --- | --- |
| 6 s | 1400 ms | 23.3% of film | dominant beat — justify it | 4 such beats would fill the film |
| 10 s | 1400 ms | 14.0% of film | major beat | 7 such beats would fill the film |
| 15 s | 1400 ms | 9.3% of film | supporting beat | 11 such beats would fill the film |
| 24 s | 1400 ms | 5.8% of film | supporting beat | 17 such beats would fill the film |
| 30 s | 1400 ms | 4.7% of film | punctuation only | 21 such beats would fill the film |
| 45 s | 1400 ms | 3.1% of film | punctuation only | 32 such beats would fill the film |
| 60 s | 1400 ms | 2.3% of film | punctuation only | 43 such beats would fill the film |
| 90 s | 1400 ms | 1.6% of film | punctuation only | 64 such beats would fill the film |

### C8. Easing progress samples

Progress at each 10% of duration, plus overshoot beyond the end value, the time to reach 50% and 90% of travel, and peak velocity as a multiple of average velocity. Read the 90% column as 'perceived arrival': expo.out feels finished long before it is, which is exactly why it suits entrances with long holds after them.

| Easing | 0% | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% | Overshoot | t→50% | t→90% | Peak vel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `expo.out` | 0% | 50% | 75% | 88% | 94% | 97% | 98% | 99% | 100% | 100% | 100% | — | 10% | 33% | 6.92× |
| `power3.out` | 0% | 34% | 59% | 76% | 87% | 94% | 97% | 99% | 100% | 100% | 100% | — | 16% | 44% | 4.00× |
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
| Stake established | 0 ms | none or room tone | — |
| Count / draw | 800 ms | none or room tone | — |
| Shock or arrival | 2200 ms | none or room tone | — |
| Recovery / settle | 2400 ms | soft pop / landing | −18 to −12 dBFS peak, short decay |
| Meaning hold | 4400 ms | silence (hold is sound design) | — |

### D4. Failure diagnostics (expanded)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Counter feels like loading | Linear, no stake, no arrival colour | Ease-out + stake beat + semantic arrival. |
| Chart reads as decoration | Shape unrelated to counter/story | Sync driver; shape must change meaning. |
| Final value missed | Hold too short / label competing | 1000 ms hold, label small, number hero. |
| Feels like a template | Technique applied without protagonist or proof | Attach to protagonist object and a UI state change |
| Feels busy | Secondary motion competing at same amplitude | Motion hierarchy: primary readable first, ambient ≤10% amplitude |
| Feels slow | Holds without micro-drift or background life | 1–2% micro-drift, slow background actor, never new information |
| Feels cheap | Linear easing, plain fades, default colours | Expo/power easings, blur-drift exits, one-accent system |
| Viewer remembers effect, not product | Technique louder than proof | Shorten technique, lengthen proof hold; remove effect if story clarifies |


---
Previous: `12-giant-type.md` · Next: `easing-curve-library.md` · Index: `README.md`
