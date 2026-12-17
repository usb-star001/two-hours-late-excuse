# Two Hours Late, One Perfect Excuse

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/usb-star001/two-hours-late-excuse/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/usb-star001/two-hours-late-excuse/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

Entry for the make.fun bounty [Two Hours Late, One Perfect Excuse](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3): a program that writes one short text message, the excuse a person fires off to their boss after waking up 2 hours late.

## The line (24 words, 131 characters)

> Sorry boss, running late: my 6:40 alarm became a fire drill in my dream, I evacuated to the couch, and stayed evacuated until 8:52.

Why it fits: it reads as a flustered text to a boss (apologetic surface, running now), gives exact times (6:40 alarm, 8:52 wake-up, 2 hours 12 minutes late), a concrete physical chain anyone who has overslept recognizes (the alarm becomes a dream fire drill, evacuation to the couch), and ends on its twist: the sender stayed evacuated.

## Run

```sh
python3 main.py
```

Writes the line deterministically to `/output/entry.txt` (UTF-8, one message, identical bytes every run).
