# 54 — Stream clipping and "ground noise" after V26

**File:** `console/GHC BROADCAST V27.snap` (built on V26). **One value changed.**

## Cause: FX15 TAPE, put back by V26

| | |
|---|---|
| Matrix 5 fader, V26 | −32.08 dB |
| The hand-set level that was clean (doc 26) | −30.50 dB |
| Difference | **V26 is 1.58 dB QUIETER** |

**So level was not the new variable.** What changed is that V26 reinstated
Matrix 5's **pre-insert: FX15 TAPE** — a tape-saturation emulation at drive 5,
22% mix, sitting **before** the −32 dB fader where it sees the signal at full
level.

Tape emulation adds harmonic distortion. That is its entire purpose. On the
stream it reads as grit and edge — which is exactly what "clipping and ground
noise" sounds like.

**This is the third time this repo has had to establish the same thing:
"ground noise" here has never been a ground loop.** Doc 26 proved it by
reducing level; this time it is a saturator.

## How it got reinstated

The Matrix 5 inserts were present in the **original March file**. Every version
V1–V26 inherited them, because each was built by deep-copying the one before.

Somebody cleared them at the desk — almost certainly because of this exact
problem. My files never knew that, so when V26 was loaded it put them back.

**V26's release note warned about this specifically:** *"It will put Matrix 5's
inserts back. Your desk has them cleared. If that was deliberate — someone
pulled the tape or limiter for a reason — this undoes it."* That is what
happened.

## The fix on the desk, if you have not loaded V27

**Matrix 5 → pre-insert → OFF.** One toggle, and the grit goes.

## What V27 changes

`/mtx/5/preins/on: true → false`

The FX15 assignment is **kept** rather than cleared, so the tape is visible and
one toggle away instead of lost. Its settings are untouched.

Everything else in V26 — the P16 layout, Pastor's low end, the crowd level, the
stream balance — is unchanged. All 40 channels, every bus and main, matrices 1–4
and 6–8, every FX slot, the whole patch: byte-identical.

**FX16 LIMITER is left in circuit.** It is inert at this level (established in
doc 41), so it neither helps nor harms, and leaving it keeps the slot ready if
the gain structure is ever corrected.

## The stream chain as it now stands

```
Bus 7 BROADCAST   EQ -> COMP 2:1 @ -18 -> FX10 C5-CMB
Matrix 5 STREAM   pre-insert BYPASSED
                  ECL33  (limiter @ -1, comp 2:1 @ -15)
                  fader -32.08 dB
                  post-insert FX16 LIMITER (inert)
               -> LCL 4/5 -> GoStream
```

## If you want tape back later

It is a legitimate tool and part of what makes a stream sound produced — but it
has to be driven correctly:

1. Drop **drive from 5 to 2**.
2. Drop **mix from 22% to about 10%**.
3. Turn the insert on and listen on one song.

Do it at a soundcheck, not live, and only with a recording to judge it by. At
drive 5 into a full-level signal it is doing far more than "a bit of warmth".

## The standing lesson

**The desk is the source of truth, not this repository.** My files are a lineage
descended from one March snapshot; the console has been edited live since, and
every live edit is invisible here. Loading any of my files overwrites those
edits.

Before loading anything else: **save the current scene and send it**, so the
next file is built on what is actually running.
