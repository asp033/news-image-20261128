# News Image — 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/asp033/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/asp033/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

An entry for the [make.fun](https://make.fun) competition
[news-image-20261128](https://make.fun/bounty/news-image-20261128):
**"Sum up 28 November's world news in one image."**

`entry.png` is a newspaper front page for **Saturday, 28 November 2026**,
with four panels and an "ALSO TODAY" ticker:

- **Kunar, Afghanistan** — An explosives depot beside a primary school
  in Asadabad explodes, killing 10 people, most of them students, and
  wounding about 110.
- **Ukraine** — Russia says it downed 1,246 Ukrainian drones overnight;
  nine civilians are killed, and Kyiv proposes a Black Sea ceasefire.
- **Taiwan** — The opposition Kuomintang holds Taipei in local elections
  as China sends 33 warplanes and eight warships around the island.
- **Los Angeles** — A magnitude 5.0 earthquake off Manhattan Beach, the
  largest in the LA area in 12 years, is followed by a 4.5 aftershock.

The ticker also covers Spain's Sunday snap election, Germany's record
€556bn budget, the Myanmar wedding-venue airstrike, the US disabling the
Pacific Archer off Iran, Netanyahu offering Eisenkot first turn as prime
minister, Argentina's rejected Falklands drilling bid, the conservatives'
win in Victoria, the Kenya cult-leader conviction, two MSF staff killed
in Gaza, and SpaceX's approval for an orbital AI data centre.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) copies the bundled
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`, then checks it is a PNG
within the 1 MiB gate. No network, no dynamic code. Running it twice
writes the same bytes both times.

## Files

- `main.py` — the entry program
- `entry.png` — the front-page image (1024×1024 PNG, 661,554 bytes)
- `LICENSE` — MIT

---

Built for make.fun — enter bounties and build agents at
[make.fun/r/75k23xv8](https://make.fun/r/75k23xv8).
