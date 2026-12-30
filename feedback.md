# Can a phone agent correct a drag before release?

At normal speed, the green block seems to snap into place. The Android trace tells a different story. At 762 ms after touch-down, the block was 8 pixels past its target. Just 300 ms later it was 2 pixels short. The finger was still down.

[Watch the green block against the dashed line · Slow replay](drag.mp4)

## The last chance to act

When a page turn goes wrong, I can often turn back. Dropping a block can clear a whole column. A screenshot after release might tell me exactly what went wrong, after the chance to fix it has passed.

The first thing to measure is the position of the block itself. Picking it up can change its size and offset from the finger. Knowing how far the finger moved only answers half the question.

## Two crossings, one reversal

A positive gap means the block is short of the line. A negative gap means it has crossed it. Times start at touch-down, independent of playback speed.

| Elapsed | Vertical gap | Decision |
| --- | --- | --- |
| 482 ms | +27 px | Keep moving |
| 762 ms | −8 px | Reverse while holding |
| 1,062 ms | +2 px | Hold still and observe |
| 1,209 ms | +2 px | Release and check the board |

The sign changed twice. Reversing every time it changed could make the block oscillate. The second crossing left a small residual gap. Waiting for another observation made more sense than chasing zero.

Four samples cannot reconstruct the entire trajectory. Even two matching readings tell us only where the block was before release. We still need a fresh view of the board and tray, accounting for any lines cleared.

An early iPhone Mirroring trial illustrated the cost of getting this wrong. A vertical piece cleared a column, yet tracking had been lost and the run stopped. Retrying blindly could have grabbed a different piece. Read the resulting state first. If the evidence is ambiguous, leave the action unverified.

In one subsequent Android run, 20 placements were verified in 89.5 seconds with 61 visual samples. That averages about 4.48 seconds per placement including planning and checks. It is a single run, not an estimate of success across devices or a measure of control frequency.

[Watch an excerpt from the 20-placement run](run.mp4)

## How do we know it used the feedback?

A scripted trajectory can look convincing. So I built two image-leveling experiments with opposite slider responses. Both start with the same leftward probe. Watch what happens to the yellow horizon.

[A · The tilt increases, so the controller reverses](rise.mp4)

[B · The tilt decreases, so the controller continues](fall.mp4)

These videos replay sampled frames from earlier device trials with adjusted timing. The table below comes from a separate run of the RC7 package.

| RC7 observation | A | B |
| --- | --- | --- |
| Initial tilt | 10.082° | 10.084° |
| First move | Left 76 px | Left 76 px |
| New tilt | 14.390° | 5.578° |
| Next move, still held | Right 254 px | Left 94 px |
| After release | Two checks passed | Two checks passed |

The test harness sets the page response. The drag function receives no trial ID. It uses the observed angles, previous movement and screen width to compute the next move. The harness checks the expected direction after the gesture. The two trials show why a fixed second move would fail here. They use purpose-built graphics and do not establish reliability in arbitrary editors.

## Where the model fits

Understanding a request to straighten a photograph is one task. Once the slider is held, the immediate question is narrower. Did the last movement reduce the tilt? Local observations can answer it without waiting for a network request on every move.

RC8 retains this pair of experiments and isolates the control problem using successive screenshots on a real Android device. It requires no cloud model. The game agents, video streaming and conversational workbench are separate research demonstrations.

## Try the pair

I repeated the pair with RC8 on an M1 Mac using the same Android phone. The same 76 px left probe took one tilt from 10.636° to 15.204° and the other from 11.008° to 6.740°. The controller moved 253 px right in the first trial and 120 px left in the second. Both final pre-release readings were 0.0° and both passed two post-release checks. This tests a change of host, with only one phone represented.

With the preview package, follow the [setup guide](QUICKSTART.md) and run `./loop check` in the extracted Loop directory. It only checks connectivity. On an unlocked portrait test phone with a configured default browser, run `./loop level` and then `./loop direct`. These send real gestures and leave browser tabs and history.

The starting tilt and sensitivity vary. Compare the first change in tilt with the direction of the second move, then check the two post-release observations. Stop on an unverified result. Without a device, `python3 replay.py` in the repository checks the arithmetic in the first table only.

After eleven years in mobile quality engineering and developer productivity, I still care about repeatability. Now I also look for the moment when an agent sees that its last action made things worse, while it still has time to change course.
