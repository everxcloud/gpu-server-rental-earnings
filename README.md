# GPU server rental earnings calculator (December 2026)

**How much can you earn renting out your GPU server?** At the renter prices listed on EverXCloud on 30 December 2026, one RTX 4090 rented half of the month brings about **96 USD a month after a 25 % example fee**, against about **28 USD of electricity** at $0.15 per kWh. One RTX PRO 6000 rented half the time brings about **485 USD a month**, against **36 USD** of power. The rest of this page shows how those numbers are built, so you can replace each input with your own.

This repository holds one small Python file, `earnings.py`, and the table below. No account, no key, no network call: it runs offline.

## Why another calculator

Most "earn with your GPU" pages quote a single monthly figure. That figure hides the three things that decide whether you make money:

1. **Occupancy**: the share of the month somebody is actually paying for your card. Nobody can promise it to you, so the script makes you type it.
2. **Electricity**: a 4090 under load draws about 450 W; idle, the whole server still draws something. At $0.30 per kWh (common in Europe) that changes the answer for small cards.
3. **The platform fee**: every marketplace takes one. The script asks for it as a fraction. The 0.25 default is only an example; use the fee shown in your own account before you list.

## The prices used (read 30 Dec 2026, 00:11 UTC)

Renter prices are the Marketplace prices per GPU-hour in the [public price feed](https://everxcloud.ai/pricing.json?utm_source=github&utm_medium=parasite&utm_campaign=ps-louer-son-gpu). On the Marketplace, sellers set them; the feed lists what a renter would pay.

| GPU | VRAM | Renter price / GPU-hour | Board power (NVIDIA spec) |
|---|---|---|---|
| RTX 4090 | 24 GB | $0.35 | 450 W |
| RTX 5090 | 32 GB | $0.90 | 575 W |
| RTX PRO 6000 Blackwell Server Edition | 96 GB | $1.77 | 600 W |
| H100 PCIe | 80 GB | $2.60 | 350 W |

Prices move: on the same feed, the RTX PRO 6000 Marketplace listing also exists as an interruptible offer from $1.08 per hour, and slices of it (MIG 1g.24gb) from $0.45. If your card is in demand mostly as slices, run the script with `--price` set to what you see.

Own a card that is not in the table? The same feed lists the [A100 SXM 40GB](https://everxcloud.ai/en/gpu/a100-sxm-40gb?utm_source=github&utm_medium=parasite&utm_campaign=ps-louer-son-gpu) on the Marketplace from $0.88 per GPU-hour (read 30 Dec 2026, 09:10 UTC). `--gpu` only knows the four cards above, so run `python earnings.py --gpu "H100 PCIe" --price 0.88`: the H100 PCIe is rated 350 W against 400 W for the A100 SXM, so the electricity line comes out slightly low.

## Results: one GPU, $0.15 per kWh, 25 % example fee

Each cell reads **after fee / electricity / profit**, in USD per month (730 hours). Electricity counts full board power while rented and 60 W idle otherwise.

| GPU | 25 % of the month rented | 50 % | 75 % |
|---|---|---|---|
| RTX 4090 | 48 / 17 / **31** | 96 / 28 / **68** | 144 / 39 / **105** |
| RTX 5090 | 123 / 21 / **103** | 246 / 35 / **212** | 370 / 49 / **321** |
| RTX PRO 6000 | 242 / 21 / **221** | 485 / 36 / **448** | 727 / 51 / **676** |
| H100 PCIe | 356 / 15 / **341** | 712 / 22 / **689** | 1,068 / 30 / **1,037** |

Three things this table says that a single headline number does not:

- **The 4090 is the only card where electricity matters a lot.** At $0.30 per kWh, it needs to be rented about 13 % of the month just to cover power. The RTX PRO 6000 covers its power at 2 %.
- **Data-centre cards earn more per watt.** The H100 PCIe draws less than a 4090 and rents for more than seven times the price.
- **Occupancy is the whole game.** Going from 25 % to 75 % triples profit on every card. Reliability (uptime, fast network, clean drivers) is what moves occupancy, not the price alone.

## Run it

```bash
git clone https://github.com/everxcloud/gpu-server-rental-earnings
cd gpu-server-rental-earnings
python3 earnings.py --gpu "RTX 4090" --count 2 --occupancy 0.6 --kwh 0.18 --fee 0.25
```

Output for that example (two 4090s, rented 60 % of the time, $0.18 per kWh):

```
  rented_h: 438.00
     gross: 306.60
 after_fee: 229.95
     power: 77.26
    profit: 152.69
```

Options:

| Flag | Meaning | Default |
|---|---|---|
| `--gpu` | one of the four cards above | RTX 4090 |
| `--count` | GPUs in the server | 1 |
| `--occupancy` | share of the month rented, 0 to 1 | 0.5 |
| `--kwh` | your electricity price, USD per kWh | 0.15 |
| `--fee` | platform fee as a fraction | 0.25 (example) |
| `--price` | override the renter price per GPU-hour | feed price |

## What the script leaves out on purpose

- **Hardware cost and depreciation.** If you bought the card for gaming or for your own training, it is already paid for; if you buy one to rent it out, divide its price by the monthly profit to see the payback time.
- **Internet.** Renters need a stable uplink; most home fibre lines are fine, but a metered line is not.
- **Tax.** Rental income is income where you live.
- **Cooling.** A server in a closet needs airflow; add a few percent of power if you run extra fans or AC.

## How to raise occupancy

From what renters filter on when they search the Marketplace:

1. **VRAM first.** 24 GB cards compete with many others; 48 GB and 96 GB cards are rarer.
2. **Clean images.** Current NVIDIA driver and CUDA, Docker working, no leftover processes.
3. **Honest uptime.** A server that drops mid-job loses the next rental too.
4. **Slices.** A 96 GB card split into MIG slices can serve several small jobs at once instead of waiting for one big renter.

## Listing a server

If the numbers work for you, the steps to list a machine, the identity check before the first payout and how the fee is shown before you publish are on the [how it works page](https://everxcloud.ai/en/how-it-works?utm_source=github&utm_medium=parasite&utm_campaign=ps-louer-son-gpu). Renters there pay by the hour; you keep control of when the machine is available.

## License

Code: MIT. Text and the dated table: CC BY 4.0. Written by Zachary Astruc, EverXCloud.
