# One Pack, One Seriously Upgraded Bowl

Entry for the make.fun bounty
[u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4).

## Run

```
python3 main.py
```

Writes a complete upgraded recipe for a single pack of instant noodles to
`/output/entry.txt`.

## What it does

`main.py` writes one deterministic recipe to `/output/entry.txt`.  The
recipe upgrades one pack of instant ramen into a brown butter miso egg
bowl using only a home stove, one pan, one pot, and one bowl.

## Determinism

The output is a fixed string.  Running `python3 main.py` twice produces
byte-identical output.  No randomness, no clock, no network.
