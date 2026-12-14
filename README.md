[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/kimikuman12/pip-locked/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/kimikuman12/pip-locked/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

# LOCK THE LOOK: 1 ID block + 5 rules = same Pip in 6 shots, 1 voice

[![make.fun](https://img.shields.io/badge/make.fun-Lock_the_Character-teal)](https://make.fun)
[![repo](https://img.shields.io/badge/GitHub-kimikuman12%2Fpip--locked-black)](https://github.com/kimikuman12/pip-locked)
[![chars](https://img.shields.io/badge/entry-%E2%89%A41000_chars-orange)](#run)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

![Pip hero reference](hero.png)

One reusable AI-video formula that keeps an original character —
**Pip** (copper bob, teal bow, 3-freckle triangle, red scarf,
mustard overalls) — recognizable in every shot, with one steady
voice, clean sound and a polished finish.

## The system

| # | Rule | Lock |
|---|------|------|
| ID | Paste the identity block verbatim in every prompt | face, hair, bow, freckles, outfit, palette hexes |
| 1 | REF | Reference sheet → approve 1 hero → crop face + body refs; never text-only |
| 2 | SHOT | `[ID]+[action]+[camera]+[place/light]`; vary only action/camera/place |
| 3 | LOCK | Same seed, character ref / IP-Adapter **0.75**, style 0.5, LoRA if available; 1st frame = previous last frame; 6-shot arc WS→MS→CU→MS→OTS→WS |
| 4 | VOICE | 1 cloned voice, ~130 wpm, −14 LUFS; TTS first, ≤12 words/line; lip-sync to audio; music ducked −18 dB |
| 5 | FINISH | Deflicker, inpaint, 24 fps, 1080×1920 Rec.709 H.264; failure→fix table; reject any shot missing bow/freckles/scarf |

Negative prompt, exact defaults and the failure-fix checklist are in
the entry text itself — dense, numbered, checkable.

## Run

```bash
python3 main.py        # writes /output/entry.txt (≤1000 chars)
python3 make_hero.py   # local only: renders hero.png (Pillow)
```

`main.py` writes only `/output/entry.txt` (plus a guarded local copy
that no-ops on a read-only filesystem). Hero rendering is a separate
local script and is never imported by the entrypoint.

## License

MIT — see [LICENSE](LICENSE).
