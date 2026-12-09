[![ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/mattchen1029/eth-tomorrow-price-call-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/mattchen1029/eth-tomorrow-price-call-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

# ETH Tomorrow: Sharpest Price Call Wins

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4): the single sharpest call on ETH for the next trading day (Dec 10, 2026), in one or two sentences, up to 240 characters — one direction, one key catalyst, one exact invalidation level.

## The call

> ETH closes Dec 10 at $1,380 after the Fed's 19:00 UTC hike and hawkish statement extend its 13% weekly slide. Wrong if ETH closes Dec 10 above $1,470.

Built 2026-12-09 with ETH near $1,430 (24h range $1,407–$1,467), down ~13% on the week and ~32% on the month. Direction: down, to a $1,380 close. Catalyst: the Fed's 19:00 UTC rate decision and hawkish statement — a specific, checkable event. Invalidation: a Dec 10 close above $1,470, which would break the bearish structure the call rests on.

## Run

```sh
python3 main.py            # writes the call to /output/entry.txt
```

The program validates the call before writing: 1–240 characters, one or two sentences, a target price and an invalidation price present, and an explicit invalidation statement.

## License

MIT — see [LICENSE](LICENSE).
