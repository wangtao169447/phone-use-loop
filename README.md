# Phone Use Loop · Real-time Computer Use for Mobile.

[Website and demos](https://wangtao169447.github.io/phone-use-loop/en.html) · [Download RC8 and checksums](https://github.com/wangtao169447/phone-use-loop/releases/tag/v0.1.0-rc.8)

See. Act. Correct.

[中文](README.zh-CN.md) · [30s](Loop-30.mp4) · [Can a phone agent correct a drag before release?](feedback.md)

A block overshoots. Release it and the board changes. Phone Use Loop watches the screen during a gesture, corrects its direction and checks the result after release.

[![Phone Use Loop](cover.jpg)](Loop-30.mp4)

## What can I reproduce on my phone?

**Developer Preview RC8 · Android device lab**

Connect one USB-authorized Android test phone to an Apple Silicon Mac. Four local browser experiments use successive screenshots and real gestures. No model keys required.

[First run and coding assistant prompt](QUICKSTART.md)

In the extracted Loop folder, run `./loop check` for connectivity, then `./loop observe` to open the page and watch without tapping. When ready for real input, run `./loop all`.

| Command | Trial | Watch for |
|---|---|---|
| `./loop motion` | Moving target | Predict the blue dot. Verify disappearance and green feedback. |
| `./loop level` | Reverse | The first move worsens tilt. Reverse before release. |
| `./loop direct` | Continue | The same probe helps. Continue left and check two frames after release. |
| `./loop rank` | Return | Read the score on the detail page, then match all three entries on return. |

M1 trial · Both drags started 76 px left. When tilt increased, the controller reversed 253 px. When it decreased, it continued 120 px left. Both passed two checks after release.

Tested on one M1 Mac running macOS 26.3 with one Android phone. Deployment target macOS 12+. Other systems and phones remain unverified. Ad hoc signed and not notarized. macOS may block first launch.

Games, the reader and iPhone Mirroring are separate research demos. RC8 excludes those tasks, conversational control, video streaming and online learning.

Offline replay is separate. Run `python3 replay.py` to inspect four published readings without a phone.

## From screenshot planning to live control

Device drivers send taps and swipes. A screenshot can help a model choose a button. When the target moves or release commits a placement, the next observation must happen during the action. A model can interpret a complex goal. Local vision tracks changes, the controller continues, reverses or stops, and a fresh observation checks the result.

### Can it correct a drag before release?

Android · Block Blast · **One drag, one reversal**

The green block crosses its target. Releasing would commit the move.

27 px short → 8 px past → 2 px short

[Watch clip](drag.mp4) · Slow replay. Two matching readings before release, then a fresh board check.

### When should the next tap happen?

Android · Flappy Bird · **10 points in one run**

Watch the gap ahead. A tap too early clips the top, too late clips the bottom.

Find gap → Check height → Tap or wait

[Demo at 0:06](Loop-30.mp4#t=6) · Game-specific prototype. Reconstructed timing does not measure latency.

### Where will the target be?

Android · Plants vs. Zombies · **One tap lands**

Follow the glowing pickup. By the time a tap lands, the old position may be empty.

Human selection → Track 4 frames → Lead the tap

[Watch clip](track.mp4) · Slow replay. A person supplied the initial target. Tracking and tapping followed automatically.

### What if the photo tilts further?

Android · Lab A · **0.11° after reversal**

Watch the horizon tilt further after a left probe. The controller reverses while holding.

Start 9.19° → Worse 13.10° → Reverse

[Watch clip](rise.mp4) · Controlled editor. Device samples shown in order with reconstructed timing.

### Same first move. Reverse again?

Android · Lab B · **0.00° without reversal**

Here the angle shrinks. Continuing left levels the image. A fixed reversal would fail.

Start 11.36° → Better 7.22° → Keep left

[Watch clip](fall.mp4) · Controlled counterpart. Same probe direction, retimed device samples.

### Which way joins the two rings?

iPhone · Mirroring · **1.49° after release**

Watch the seam between rings widen as the slider moves left.

Gap 49.63° → Worse 61.22° → Move right

[Watch clip](wheel.mp4) · Controlled studio via iPhone Mirroring. Slow replay. Two post-release frames passed.

### What happens after a line clears?

Android · Block Blast · **20 placements verified**

A line clear changes the available space. Each placement starts from the updated board.

Find space → Place → Check board

[Watch clip](run.mp4) · Excerpt from one 89.5 s run with 61 visual samples. Not an aggregate success rate.

### Did it return to the same place?

Android · Reader · **1 of 4 runs passed**

Open a book, turn a page and return. Check the original list again on exit.

Save top three → Check page → Match list

[View still](roundtrip.jpg) · Successful scripted run shown. Preset title, entry and direction. Six actions, 23 UI reads. Text blurred.

## How did Skydive inspire this project?

Trying Skydive with iPhone Mirroring on a Mac led me to ask how mobile Computer Use could adapt within a single gesture. This is an independent project with no Skydive integration.

[Wang Dong](https://github.com/wangtao169447)

[中文环境准备和助手提示词](START-HERE.md) · [AI-assisted setup](QUICKSTART.md)
