# Smallest Sweetheart

[![make.fun](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/mehrshad22020/smallest-sweetheart-makefun/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/mehrshad22020/smallest-sweetheart-makefun/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

A tiny offline Python 3.13 companion for the
[Smallest Sweetheart](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
bounty: one program, `main.py`, standard library only.

## How it works

Per the kit, each test case arrives as a file: the program reads every
`/input/<id>.in` (one JSON line: name, mood, history, message) and writes
`/output/<id>.out` (one JSON line: `{"reply", "remember"}`). With no
`/input` directory it falls back to stdin → stdout.

The reply always uses the given name exactly as given and one word from
that mood's published list; it names every person/pet/place from any
earlier user line the new message brings up (shared word of 3+ letters)
and nobody else; it remembers the name and every name in the message;
and if the reply would repeat the companion's last line word for word,
it adds "truly." so it differs.

## Verify

```sh
node <kit>/examples/reference/checker/pack/main.ts <in> /dev/null <out>
```

Passes all 10 public cases (ex1, ex2, p01–p08) and 6 extra edge cases
(no-repeat trigger, apostrophe/hyphen names, recall by name word,
multiple brought-up lines, empty history, message-name remember).
