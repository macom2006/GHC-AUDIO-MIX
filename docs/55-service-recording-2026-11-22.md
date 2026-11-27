# 55 — Measured: the stream of "Night of Exousia – Day 20"

**Source:** audio from the stream video, five parts, 48 kHz stereo AAC 157 kb/s,
109.5 minutes. (An earlier 24 kHz mono 34 kb/s export of the same service was
set aside — it was an L+R fold-down and too degraded to judge tone from.)

This is the first measurement of what viewers actually receive.

## 1. The stream is mono

L and R are **bit-identical — 100.00 % of samples**, in worship and in
preaching. L−R is digital silence. Everything panned on the desk, and the
spaced crowd pair, is folded to mono before it reaches the viewer.

## 2. It is hard-clipping, at a ceiling of exactly half scale

Amplitude histogram, loudest worship (8–16 min): falls smoothly, then **doubles
in the −6.5…−6.0 dBFS bin and drops off a cliff above it.** The pile-up centres
on 16 250–16 400 counts; half scale is 16 384 (−6.02 dBFS). Flat plateaus on the
ceiling run up to **1.75 ms**.

| Section | Seconds that touch the ceiling |
|---|---|
| Worship, 5–15 min | **100 %** |
| Worship, 20–28 min | 93–95 % |
| Worship, 43–50 min | 86–100 % |
| Closing song, 106–110 min | 82 % |
| Preaching, 60–95 min | 8–17 % (grazes it) |

A ceiling at exactly half scale on a bit-identical L/R pair is the signature of
**a signal clipped at full scale and then folded to mono at −6 dB.** So the clip
happens *before* the mono fold-down — at the input stage of whatever does that
fold-down. With Matrix 5 leaving the WING around −32 dB, the console is not the
stage that is running out of headroom. **The GoStream audio input is.**

## 3. The "ground noise" is not hum. It is clipping plus hiss.

Mains components in the pauses between the Pastor's words: 60 Hz at −81 dBFS,
120 Hz at −74, 180 Hz at −76 — each within 6 dB of its neighbours. Negligible.
**There is no ground loop.**

What is there:

- **Clipping distortion** through every worship song (above).
- **A broadband floor at −55 dBFS** in the pauses against speech at −19 dBFS —
  **36 dB signal-to-noise.** A clean stream runs 55–60 dB. The floor is flat
  from 1 kHz to 16 kHz, which is electronic hiss, not room sound.

Both have one cause: **a deliberately weak signal (−32 dB) being amplified by a
high-gain input.** The gain hisses in the quiet parts and clips in the loud ones.
Doc 26 softened its warning that the −30 dB trim would cost signal-to-noise.
This measurement says the warning was right.

## 4. Worship is 8.6 LU louder than preaching

| Part | Minutes | Content | Loudness |
|---|---|---|---|
| 1 | 0–23 | worship | **−11.3 LUFS** |
| 2 | 23–45 | worship / quiet | −12.9 LUFS (range 21.5 LU) |
| 3 | 45–68 | worship → sermon | −14.1 LUFS |
| 4 | 68–91 | **preaching** | **−19.9 LUFS** |
| 5 | 91–110 | sermon → song | −14.5 LUFS (range 21.5 LU) |

That is the volume fluctuation. A viewer who sets their volume for the sermon
gets worship 8–9 dB louder, clipped.

## 5. Tone (valid to ~15 kHz in these files)

Relative to 1 kHz:

| Hz | Worship | Preaching |
|---|---|---|
| 63 | −6.3 | −38.6 |
| 100 | −7.4 | **−20.9** |
| 160 | −9.7 | −9.9 |
| 250–400 | −6.4 | −5.7 / −3.4 |
| 630 | −0.6 | −0.9 |
| 1 k | 0.0 | 0.0 |
| 2.5 k | −5.1 | −8.0 |
| 4 k | −4.2 | **−9.0** |
| 6.3 k | −4.9 | **−15.2** |
| 10 k | −8.9 | −13.8 |

- **Worship is mid-heavy:** 630 Hz–1 kHz sits 6–10 dB above everything below
  400 Hz and 4–5 dB above the presence band. Boxy, thin underneath. (Clipping
  adds false high-frequency energy, so the real top end is lower than shown.)
- **Preaching confirms doc 48 on the stream:** 100 Hz is 21 dB down — the
  165 Hz high-pass is still on the desk, i.e. V21's fix is not loaded.
- **Preaching is also dull:** −9 dB at 4 kHz and −15 dB at 6.3 kHz. That is
  where consonants live.

## Corrections to earlier docs

- **Doc 54** blamed FX15 TAPE for the clipping. A 22 % tape blend cannot produce
  a hard ceiling at half scale. The measured clip is downstream of the console.
  Bypassing the tape is harmless but it was not the measured cause.
- **Doc 26** called the signal-to-noise cost of the −30 dB trim acceptable. At
  36 dB it is not.
- **Doc 45's** mono-cancellation concern is now fully live: the whole stream is
  mono.

## The fix is on the GoStream, in this order

At a soundcheck, with the band playing its loudest chorus:

1. **Stereo.** Audio page: Mic 1 pan hard left, Mic 2 pan hard right (doc 25).
   Confirm both input meters move — if only one does, a cable or WING output is
   dead.
2. **Clipping.** Input type **Line**. Turn the input gain down until the
   GoStream input meters peak around **−12** on the loudest chorus and never
   reach the top. From this recording that is at least 12 dB less than now.
3. **Level.** Make the loudness back up *after* the input stage — the GoStream's
   master/stream level — never with the input gain.
4. **Hiss.** Then trade gain between the boxes: every dB added on WING Matrix 5
   is a dB removed from the GoStream input gain. Moving 10 dB that way lowers
   the hiss by about the same amount. Re-check the −12 peak after each move.

## Then, on the WING

5. **Close the worship/sermon gap** — stream-only, no riding needed: BC BAND →
   Bus 7 from 0 to −4, BC VOX → Bus 7 from −5 to −9. Speech stays where it is.
6. **Pastor's low end** — the three values in doc 48.
7. Tone work on worship (the 630 Hz–1 kHz dominance) and speech presence waits
   for a recording made *after* steps 1–4, because clipping contaminates every
   spectrum taken through it.

## What would make the next measurement definitive

A WING-LIVE SD-card recording of Matrix 5 from the same service as a stream
download. Comparing the two shows exactly what the GoStream stage adds.

---

# V28 — the part of the fix a WING file can carry

**File:** `console/GHC BROADCAST V28.snap` (built on V27). Five values.

| | V27 | V28 |
|---|---|---|
| BC BAND → Bus 7 | 0.0 | **−4.0** |
| BC VOX → Bus 7 | −5.0 | **−9.0** |
| Inst Verb → Bus 7 | −1.0 | **−5.0** (tracks the band) |
| Vox Verb → Bus 7 | −4.0 | **−8.0** (tracks the vocals) |
| Matrix 5 STREAM fader | −32.08 | **−40.08** |

At the GoStream input that is **music 12 dB lower, speech 8 dB lower**. Worship
was overloading the input by roughly 7–10 dB, so the clipping should stop, and
the worship/sermon gap closes by 4 dB.

Stream-only: all 40 channels, the mains, the PA matrices, buses 1–12, every FX
slot and the patch are identical, and the reverbs' house and wedge feeds are
untouched. It also carries V21's Pastor low-end fix and V27's tape bypass.

## What it cannot do, and what it costs

A WING snapshot cannot change GoStream settings, so two things remain:

- **The stream is still mono** until the GoStream pans are set (Mic 1 hard
  left, Mic 2 hard right).
- **The stream will be about 8 dB quieter, and the hiss does not drop with it.**
  The hiss comes from the GoStream's input gain, which this file cannot reach.
  Raise the GoStream's *output/master* level to bring the loudness back — not
  its input gain.

This file trades clipping for a quieter stream. The complete fix is still the
GoStream input: Line type, gain down, then the level handed back to the WING —
at which point Matrix 5 comes back up in the next file.

---

# V29 — Matrix 5 at the level found at the desk

After the GoStream inputs were reset (Type Dynamic — the unit offers only
Dynamic and Condenser — Preamp −1, both mics on and panned), the Matrix 5 fader
was set by ear and meter at the desk to **−30 dB**.

`console/GHC BROADCAST V29.snap` is V28 with `/mtx/5/fdr` −40.08 → −30.0, so a
snapshot recall no longer drags the stream feed back down. One value.

Residual noise was still reported after this change. Isolation test given to
the operator: mute Matrix 5 while monitoring the GoStream PGM on headphones —
noise that stays is the GoStream input or cabling; noise that goes is open
microphones in the mix.
