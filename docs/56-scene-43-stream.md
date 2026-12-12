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
