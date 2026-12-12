# 56 — Stream routing added to the desk's own scene 43

**Base:** `console/TONY GHC MARCH 2026 43 (desk, as received).snap` — the scene
saved off the console on 2026-12-11. This is the first file in the repo that is
the desk's real state rather than a descendant of the March snapshot.

**Result:** `console/TONY GHC MARCH 2026 43 STREAM.snap`

Brief: add the clean streaming path and its buses, as in the GHC BROADCAST
versions, to feed the GoStream Duet — and change nothing else.

Rebuild with `tools/add_stream_to_scene.py <desk scene> <V29> <output>`.

## What the desk scene had

- **Matrix 5 STREAM was patched to no output.** LCL 4 and 5 were OFF.
- **Main 1 fed Matrix 5 as well as Bus 7**, so the whole house mix was doubled
  into the stream.
- **The crowd mics fed Matrix 5 directly at 0 dB**, bypassing Bus 7.
- **No drum channel was in the stream at all.**
- Vocals went straight to Bus 7; Bus 13 "Choir Bus" was muted.
- Matrix 5 had +5.3 dB of input trim into the tape insert.

## What was added (167 values, all in the stream path)

| | |
|---|---|
| LCL out 4 / 5 | Matrix 5 L / R — the GoStream feed |
| Matrix 5 | fed by Bus 7 only; trim 0; fader −30.0; tape bypassed; EQ boosts reduced as in V9 |
| Main 1 → Matrix 5 | off |
| Bus 7 BROADCAST | fader 0, width 100, stream EQ, 2:1 glue from −18 |
| **Bus 13 → BC VOX** | unmuted, fader 0, F670 on; ten singers at 0 dB (LEAD2 +2); → Bus 7 at −9 |
| **Bus 11 → BC BAND** | was empty and unrouted; drums, bass, guitars, keys, sax, loop at the V29 levels; → Bus 7 at −4 |
| Speech | Pastor and House → Bus 7 at +3, lapel ch33 at −6 |
| Crowd | off the direct matrix send; → Bus 7 at −14 |
| Reverbs → Bus 7 | Inst Verb −5, Vox Verb −8 |

## Differences from V29, forced by "change nothing else"

- **BC BAND is Bus 11, not Bus 16.** Bus 11 is empty in this scene, so Slap on
  Bus 16 is left exactly as it was.
- **No multiband on Bus 7.** All 16 FX processors are in use here and FX10 is
  the stage-monitor speaker manager, so Bus 7's insert stays empty.
- **PC playback stays on ch34** → Bus 7 at −6, as the desk has it.
- None of the earlier channel work is carried: no Pastor low-end fix, no singer
  compressor changes, no wedge or P16 changes.

## Verified untouched

All 40 channels' faders, mutes, EQ, dynamics, gates, filters, inserts, pans and
MAIN sends; every channel send to buses other than 7, 11, 13 and Matrix 5; all
AUX; all 16 FX; DCAs, mute groups and config; buses 1–6, 8, 9, 10, 12 and 16;
the PA matrices and Main 1 processing; the input patch and every output other
than LCL 4/5.

Signal path: BC BAND and BC VOX send only to Bus 7; Bus 7 sends only to
Matrix 5; Matrix 5 is fed only by Bus 7 and reaches only LCL 4/5.

## Seen on the desk, not changed

- **OHs (ch7) is muted** and **Inst Verb (Bus 14) is muted**, so neither reaches
  the stream until unmuted.
- **PC audio has two live paths to the house:** ch34 and AUX 8 both take USB-1
  and both feed Main 1. This is the duplicate from doc 28.
- Two silent sends into Bus 11 (ch20 and AUX 7, both at −144) were left as found.

---

# STREAM 2 — Matrix 5 raised 10 dB to trade gain away from the GoStream

**File:** `console/TONY GHC MARCH 2026 43 STREAM 2.snap` — STREAM with
`/mtx/5/fdr` −30 → −20. One value.

## The recording that prompted it

`R_20261211-215558.wav`, 2 min 38 s, 24-bit, from the desk's USB recorder. In
scene 43 that recorder is patched to Main 1, and the file predates the STREAM
scene, so it is the **house mix**, not the stream.

| | |
|---|---|
| Content | one voice speaking |
| Level | −38.9 LUFS, peak −23.4 dBFS, nothing near full scale |
| Stereo | mono (side 59 dB under mid) |
| Floor in the gaps | **−81.6 dBFS** |
| Mains hum | none (60/120/180 Hz within 6 dB of the floor) |
| Tone | −18 dB at 100 Hz, −8 dB at 2.5–4 kHz, −16 dB at 8 kHz against 1 kHz |

The console's own output is clean. Together with the mute test (hiss remains
with Matrix 5 muted, goes when the GoStream mic faders drop to −20) this places
the stream hiss in the GoStream microphone inputs.

## GoStream state in the accompanying screenshot

Mic 1 preamp **+10**, Mic 2 preamp **−1**; both Dynamic (XLR), both on, panned
hard left and right, faders −10.17, meters around −20; PGM fader −8.71, limiter
on at −3.

Correction: earlier notes read the red bar under the GoStream meters as a clip
light. It is lit on every channel that is switched on and grey on those that
are off, so it most likely marks a live channel, not clipping.

## The trade

With Matrix 5 at −20 the desk sends 10 dB more, so the GoStream mic faders can
sit 10 dB lower (−20) for the same stream loudness with about 10 dB less
preamp hiss. Mic 1's preamp should come down from +10 to −1 to match Mic 2;
after that, both inputs see roughly the level Mic 1 was already handling.

---

# Matrix 5 recordings, mic open and speech (desk clock 2026-12-11 22:21–22:22)

USB recorder re-patched by the operator to Matrix 5, so these are the stream
feed as it leaves the WING, post-fader.

| | Mic open, nobody speaking | Speech |
|---|---|---|
| File | `R_20261211-222156.wav` (32 s) | `R_20261211-222232.wav` (30 s) |
| Level | RMS −91.8 dBFS, peak −72.0 | −38.5 LUFS, RMS −42.0, peak −25.7 dBFS |
| Stereo | mono | mono |
| Mains hum | none | none |
| Clipping | none | none |

**Signal-to-noise at the WING output: about 54 dB** (speech at −37.9 dBFS in its
loudest tenth against a −91.8 dBFS floor). The 22 Nov stream download measured
36 dB. The difference is what the GoStream input stage costs.

The floor's spectrum rises steadily toward 16 kHz (+12 dB against 1 kHz), which
is converter and preamp noise at a negligible level, not room sound.

An earlier 33 s Matrix 5 take (`R_20261211-221207.wav`) held only soft sustained
keys peaking at −50 dBFS and was too quiet to assess.

## Speech spectrum, and a correction to doc 55

Relative to 1 kHz: 100 Hz −20.8, 160 Hz +1.9, 400 Hz +8.0, 630 Hz +4.4,
2.5 kHz −6.1, 4 kHz −7.1, 6.3 kHz −11.9, 10 kHz −13.6.

Doc 55 and the note under "STREAM 2" called the speech "dull" because it is
6–15 dB down above 2.5 kHz. **That was the wrong yardstick.** Natural speech is
not flat: its long-term spectrum falls by roughly 5 dB per octave above 1 kHz,
which puts ordinary speech at about −5 dB at 2 kHz, −10 dB at 4 kHz and −15 dB
at 8 kHz on this scale. Measured against that, the top end here is normal, and
slightly bright at 4 kHz.

What does deviate:

- **Below 150 Hz: about 20 dB under a natural male voice.** This is the
  channel's 165 Hz high-pass and is the real cause of "lacks lows".
- **400 Hz: roughly 3 dB heavier than typical** in this take. One 30-second
  take, so not acted on.

No stream EQ change is made on this evidence.
