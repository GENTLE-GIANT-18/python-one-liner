# python-one-liner

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/GENTLE-GIANT-18/python-one-liner/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/GENTLE-GIANT-18/python-one-liner/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for make.fun's "Best One Line of Python" ($2): one line of Python that does a genuinely useful job — it reads every line from standard input, drops the duplicates, sorts what's left, and prints the clean list.

```python
import sys;print('\n'.join(sorted(set(sys.stdin.read().splitlines()))))
```

Try it: `printf 'pear\napple\npear\n' | python3 -c "$(cat entry.txt)"` prints `apple` then `pear`.

## Run it

```sh
python3 main.py   # writes the entry to /output/entry.txt
```

The one-liner itself is in `entry.txt`.
