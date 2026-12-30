# Android lab · RC8

Private release candidate. Ad hoc signed, not notarized. Apple Silicon, deployment target macOS 12 or later. Older Macs still need validation. Use an idle Android test phone. No Python, APK, cloud model or keys required.

## Paste into a local coding assistant
> Verify my Apple Silicon Mac, OS version, trusted release SHA-256, signature of loop, and Android Platform-Tools. Ask before installing dependencies. Never disable protections, remove quarantine, or transmit screen contents. Let me authorize USB debugging. Run ./loop check first. Stop on security warnings. Ask before phone actions, then run ./loop observe once and report the six observation groups and rejection reasons. Do not retry after failure.

## Manual setup
Use official [Platform-Tools](https://developer.android.com/tools/releases/platform-tools) on PATH. Connect only one USB-debugging test phone. Authorize this Mac, complete default browser setup, unlock in portrait and leave at default zoom. In the extracted Loop folder run:

    ./loop check
    ./loop observe

The second command opens the local motion trial and observes six groups without tapping. Use ./loop all only after separate confirmation for actual input. It leaves tabs and browser history. Keep the browser in front. Run ./loop motion, ./loop level, ./loop direct or ./loop rank individually to test interception, reversal, continued motion or list navigation. On STOP, check the phone before starting another trial.

The lab uses local screenshots of purpose-built shapes and digits with USB reverse forwarding. It does not include game agents, streaming vision, general language planning or online learning.
