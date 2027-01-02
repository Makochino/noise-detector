<div align="center">

# NoiseDetector

**Four roommates. One phone. Quiet hours start at 10 PM.**

[Open NoiseDetector](https://makochino.github.io/noise-detector/) · [Install on Android](#install-on-android) · [Run locally](#run-locally)

[![ND-22 preview showing the analog noise meter and a wheel pointing at Wash dishes](docs/nd-22.png)](https://makochino.github.io/noise-detector/)

<sub>ND-22 · English preview of the meter and wheel · The live interface is in Russian</sub>

</div>

## Why I built it

I share a room in Czechia with three other people. After 10 PM, we try to keep the noise down. We agreed on chores for whoever got too loud. Then we discovered a loophole.

> “That wasn’t me.”  
> “Okay, it was me. But it wasn’t *that* loud.”

So I put a phone in the middle of the room.

NoiseDetector learns how loud a normal conversation is in our room. If the noise stays above the limit, the needle gives way to a wheel of chores. We can replay the last few seconds, agree on who was responsible, and spin.

**The phone settles “how loud?” We still have to settle “who?”**

## Try it tonight

Before starting, make sure everyone in the room agrees to short audio recordings.

1. **Set the stakes.** Open **Наказания** (Chores). Use **+** to add your own ideas and **×** to remove an entry. Keep at least two. Washing the dishes and making tea are good places to start.
2. **Put the phone in the middle.** Open [the app](https://makochino.github.io/noise-detector/), tap **Пуск** (Start), and allow microphone access. You decide when quiet hours begin.
3. **Talk normally for five seconds.** Tap **По разговору (5 с)** and speak from your usual spots. The app estimates your conversation level and adds 5 dB. If the sample is too quiet or too uniform, it keeps the previous setting.
4. **When the red light comes on**, tap **Запись** (Replay) to hear what happened, then **Крутить** (Spin). Each entry gets one equal slice. The wheel takes 20 seconds to stop. Plenty of time to remember how many plates are in the sink.
5. **Tap Дальше** (Continue) to resume monitoring. Open **Журнал** (Log) to revisit the time, level, and chore, or tap **Стоп** (Stop) when you're done.

## What counts as too loud?

The default setting takes **30 readings over three seconds**. At least **21** have to exceed the threshold for the alarm to go off. A dropped spoon usually gets a pass. A loud argument about who dropped it probably won't.

| Control | What it changes |
| --- | --- |
| **Порог срабатывания** | The trigger level. If ordinary speech sets it off, try raising the threshold from −34 to −31 dB. |
| **Шум дольше** | The measurement window, from 1 to 10 seconds. A longer window lets more short bursts pass. |
| **По разговору** | Recalibrates for a different phone, seat arrangement, or room. |

The meter shows **relative microphone levels**. A reading closer to zero means a louder signal. These values depend on the phone and its position, so they can't establish whether a legal noise limit was exceeded.

## Install on Android

1. Open [NoiseDetector in Chrome](https://makochino.github.io/noise-detector/) while online.
2. Tap **⋮** and look for **Add to Home screen** or **Install app**.
3. Confirm and launch **NoiseDetector** from your home screen.

The installed app opens in its own window. The service worker caches the interface and available sound effects for offline use. You can also use it directly in the browser.

Keep the app visible while listening. It requests a screen wake lock where supported, but locking the phone or switching apps can interrupt monitoring.

## What stays on the phone?

| Data | Where it goes |
| --- | --- |
| Audio | A rolling buffer keeps the current and previous six-second chunks. On supported browsers, an alert saves those chunks in memory for replay. Reloading the page removes the clips. |
| Event history | The last 200 events stay in browser storage. **Стереть** (Clear) in the log removes the history and its replay clips. |
| Settings | Your threshold, measurement window, and custom chores stay in local storage between sessions. |

There are no accounts or audio uploads. The app loads fonts from Google Fonts and serves its files through GitHub Pages.

## Inside the ND-22

I wanted a piece of equipment that looked like it had already survived a few years in a dorm. The needle has inertia, the glass has scratches, and the two drawers slide in time with their sound effects.

- **Web Audio API** measures the microphone signal every 100 ms and computes its RMS level. **MediaRecorder** handles short replay clips.
- **SVG** draws the analog meter. **Canvas** draws the wheel once, including scratches, lettering, and the metal rim. During a spin, each frame rotates that cached image.
- **Vanilla JavaScript, HTML, and CSS** run the whole app. The manifest and service worker make it installable.

## Run locally

With Git and Python 3 installed, run the following in a terminal.

```bash
git clone https://github.com/Makochino/noise-detector.git
cd noise-detector
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [localhost:8000](http://localhost:8000) on the same computer. No build step or package install is required. For phone testing, use the HTTPS site. This project's service worker registers only over HTTPS.

<details>
<summary><strong>Where to make changes</strong></summary>

| Path | Contents |
| --- | --- |
| `index.html` | Interface, styles, detector, recorder, calibration, wheel, and log. Start with `CFG` for defaults. |
| `assets/` | Alert and wheel audio, button clicks, and drawer sounds. |
| `icons/` | Home screen and maskable app icons. |
| `manifest.webmanifest` | App name, icons, launch URL, and standalone display settings. |
| `sw.js` | Offline cache and update logic. |

</details>

---

<div align="center">
<sub>Built by <a href="https://github.com/Makochino">Makochino</a> · One less argument. Possibly cleaner dishes.</sub>
</div>
