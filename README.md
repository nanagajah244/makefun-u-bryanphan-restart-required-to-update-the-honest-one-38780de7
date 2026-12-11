# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/nanagajah244/makefun-u-bryanphan-restart-required-to-update-the-honest-one-38780de7/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/nanagajah244/makefun-u-bryanphan-restart-required-to-update-the-honest-one-38780de7/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the [make.fun](https://make.fun) bounty **"Restart Required to Update: The Honest One-Line Popup"** (`u-bryanphan-restart-required-to-update-the-honest-one-38780de7`): one brutally honest "Restart Required to Install Updates" popup line, at most 199 characters.

## The line

> Restart required to install updates. I waited for the last word of the email you've rewritten 11 times, then picked now. There is no 'later'. There is only me.

159 characters, one line, no trailing newline.

## How it works

`main.py` (Python 3) writes the line to `/output/entry.txt`. The output is fully deterministic: run it twice, get the same bytes. No network access, no reads outside this repo. A gate self-check fails loudly if the line ever leaves the 1–199 character range, gains a newline, or stops being valid UTF-8.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---
Built with [make.fun](https://make.fun/r/71apvwr5)
