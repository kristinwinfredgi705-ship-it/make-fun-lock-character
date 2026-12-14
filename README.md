# make-fun-lock-character

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/kristinwinfredgi705-ship-it/make-fun-lock-character/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/kristinwinfredgi705-ship-it/make-fun-lock-character/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Repository: kristinwinfredgi705-ship-it/make-fun-lock-character

One reusable AI-video formula that keeps an animated character
recognizable in every shot — an approved anchor sheet with exact
palette values, a slot-filled shot prompt template,
seed/reference/LoRA continuity lock, a locked voice with
sound-first dialogue and lip-sync, mix levels, finish/export
settings, and a troubleshooting line — in under 1,000 characters:

> LOCK-THE-LOOK (45s)
> 1 ANCHOR SHEET: approve first—front/¾/profile/back,6 expressions,4 poses,hands/prop. Pip:3.5 heads,round face,copper bob#B5522D+white streak,teal eyes,mustard coat#D9A441,red boots#C1272D,brass key.
> 2 SHOT: [anchor verbatim]+[1 action/emotion]+[ECU/CU/MS/WS,35/50mm,push/pan]+[place/time/key light]+[matte 3D]. Negative:new face/hair/outfit,extra fingers,morph,text,watermark.
> 3 LOCK: same seed,ref wt.85–.95 all shots;LoRA/adapter:20 crops if avail. Reuse wardrobe/prop/background plates;1 variable/render;last frame=next start;match eyeline/direction/light.
> 4 SOUND FIRST: 1 locked voice:bright alto,neutral accent. Animate to dialogue:2.5 words/s,.3s pauses,close p/b/m. Voice-16LUFS,music duck12dB,ambience-28dB,SFX=visible contact,room tone over cuts.
> 5 FINISH: pick face/hands;inpaint eyes/fingers,deflicker→2×upscale→24fps interpolate→grain;1080×1920 H.26416Mbps,AAC320k.
> FIX drift↑ref↓motion;swap→repeat anchor;flicker→deflicker first;lip lag→audio±80ms;muddy→music-3dB.

## Run it

```bash
python3 main.py
```

Validates the formula against the kit's gate (UTF-8, 1–1000
characters), writes it to `/output/entry.txt` (creating the directory
if needed), and prints it. No network, no dependencies, deterministic.
Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` somewhere else locally.

---

Entered on [make.fun](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976).
