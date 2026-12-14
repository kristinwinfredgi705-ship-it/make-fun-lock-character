"""Write the Lock-the-Look character-consistency formula to entry.txt.

The formula is a dense, end-to-end recipe for a short animated story:
an approved anchor sheet with exact identity and palette values, a
slot-filled shot prompt with a negative prompt, seed/reference/LoRA
continuity rules, a locked voice with dialogue timing and lip-sync,
mix levels, a finish/export chain, and a troubleshooting line.

Deterministic, no network, standard library only. The output directory
defaults to /output (the make.fun grader path) and can be overridden
with MAKEFUN_OUTPUT_DIR for a local run. The entry is held to the
kit gate: UTF-8 text of 1 to 1000 characters, not only white space.
"""

import os

OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 1000

ENTRY = """LOCK-THE-LOOK (45s)
1 ANCHOR SHEET: approve first—front/¾/profile/back,6 expressions,4 poses,hands/prop. Pip:3.5 heads,round face,copper bob#B5522D+white streak,teal eyes,mustard coat#D9A441,red boots#C1272D,brass key.
2 SHOT: [anchor verbatim]+[1 action/emotion]+[ECU/CU/MS/WS,35/50mm,push/pan]+[place/time/key light]+[matte 3D]. Negative:new face/hair/outfit,extra fingers,morph,text,watermark.
3 LOCK: same seed,ref wt.85–.95 all shots;LoRA/adapter:20 crops if avail. Reuse wardrobe/prop/background plates;1 variable/render;last frame=next start;match eyeline/direction/light.
4 SOUND FIRST: 1 locked voice:bright alto,neutral accent. Animate to dialogue:2.5 words/s,.3s pauses,close p/b/m. Voice-16LUFS,music duck12dB,ambience-28dB,SFX=visible contact,room tone over cuts.
5 FINISH: pick face/hands;inpaint eyes/fingers,deflicker→2×upscale→24fps interpolate→grain;1080×1920 H.26416Mbps,AAC320k.
FIX drift↑ref↓motion;swap→repeat anchor;flicker→deflicker first;lip lag→audio±80ms;muddy→music-3dB.
"""


def main() -> None:
    """Validate ENTRY against the gate and write it as entry.txt."""
    assert MIN_ENTRY_CHARS <= len(ENTRY) <= MAX_ENTRY_CHARS, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
