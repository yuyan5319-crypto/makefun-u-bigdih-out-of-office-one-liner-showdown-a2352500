# Out-of-Office One-Liner Showdown

A program that writes one short out-of-office line to `/output/entry.txt`.

## The line

> Out of office until Monday — I'm recharging somewhere sunny with no Wi-Fi and even less guilt.

One sentence, 91 characters. Warm, a little dry, and specific enough to
belong to someone who has genuinely switched off — no Wi-Fi, no meetings,
no guilt.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Stdlib only, no network, no input files. The line is baked in as a
constant in `main.py`, written by hand at build time.

## License

MIT — see [LICENSE](LICENSE).
