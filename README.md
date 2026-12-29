# Phone Use Loop

**The green block overshot. Could the agent fix it before lifting its finger?**

[中文](README.zh-CN.md) · [Watch the 30s film](control.mp4) · [Watch the reading test](roundtrip.mp4)

[![Watch the real-device demo](control.jpg)](control.mp4)

Seven and a half seconds into the film, watch the green block. The agent moved it too far, reversed direction and held still for a second reading. One continuous touch. After release, it checked three new frames to confirm the placement.

## Try the interactive replay

Download this repository as a ZIP, extract it and open [index.html](index.html). Under **One touch, four readings**, select **762 ms**, then **See in film**. Compare the result with **1062 ms**. The plot uses four observations from the device. The slow-motion video is aligned approximately.

This preview works offline without a phone, model key or install. The interactive replay shows an actual recorded run. The phone controller is private.

## Where the next action comes from

I wanted a controller that could notice a bad move before release. A screenshot taken before a drag tells me where the target is. It tells me very little about how far an object will move when I move the finger. I sample while holding, compare the new error with the previous one, and check the result again after release.

| Time | Device experiment | Observation |
| --- | --- | --- |
| 0–7.5 s | Controlled image editor on iPhone Mirroring | A left probe increased angular error from 49.63° to 61.22°. Reversing within the same hold brought it down to 1.49°. |
| 7.5–15 s | Third placement on an Android phone | Vertical error crossed zero, from +27 to −8 px. The controller reversed and measured +2 px twice before release. |
| 15–27 s | One continuous Android grid run, accelerated | 20 placements verified in 89.5 s, with 41 moves, 61 visual samples and no remote model calls. Three consecutive frames confirmed each placement. |

The first two sequences use slow motion. The successful grid run is a single example. Its result does not estimate success across other games, devices or runs.

## How do you know you got back?

In a [separate Android reading experiment](roundtrip.mp4), the screen appeared stationary while the UI tree still showed a temporary control. The agent waited for a stable reading before swiping. It compared both the text and the image after restoring the page, then checked the book details and the top three list entries on the way out.

One of four full development attempts passed. Two stopped when the reading surface could not be verified and one lost foreground confirmation. The successful experimental script took 30.45 s, six actions and 23 UI reads. The title, reading action and page direction were supplied. The return trip used two separate swipes. It tests state restoration. The control demo above tests correction during a single hold.

The reader video has Chinese annotations, blurred body text, 26.4 s of continuous footage and a 3.6 s end frame. The task timer includes checks performed before recording started. All annotations in both videos were added after capture.

A later workbench test took one instruction through the same six actions on the same phone and book. It completed in 26.91 seconds with 21 local UI reads. This is a separate run, outside the four script attempts above.

A second run on the same book took 26.60 s, again with 21 local reads. When I tried another book, the recording stopped before the first page was verified. The agent stopped before swiping. These trials are separate from the filmed run.

## About the builder

I work on mobile quality engineering and developer productivity. I’m exploring roles and collaborations in mobile agents, real-time control and evaluation. [GitHub profile](https://github.com/wangtao169447)
