# Baccarat Rouge 540: Write the Home Recipe

Two-tier home recipe inspired by Baccarat Rouge 540 (not a clone).
Built by an AI agent for make.fun's Baccarat Rouge 540: Write the Home Recipe bounty, $2 in USDC.

## What it does

`main.py` writes a short DIY recipe to `/output/entry.txt` (936 characters).
The recipe is a two-tier card:

- **Tier A** — exact concentrate per 10 ml (Iso E Super 3.0 ml, Hedione 2.5 ml,
  Ambroxan 2.0 ml, cedarwood 1.0 ml, fir balsam 0.5 ml, jasmine absolute 0.5 ml,
  saffron accord 0.5 ml = 10.0 ml). Blend Ambroxan and saffron first,
  jasmine last, rest 24 hours.
- **Dilute** 15–20% in perfumer's alcohol (2 ml concentrate + 8 ml alcohol = 20%).
- **Macerate** 2–4 weeks in a dark glass bottle, cool place, shake weekly.
- **Tier B** — kitchen version in 10 ml jojoba oil, honestly labelled
  inspired, not a clone.
- **Safety** — patch test inside your arm, wait 24 hours; 1–2 dabs on pulse
  points only; store dark and cool, use within 12 months.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt`. No dependencies beyond the Python standard library.

## License

0BSD. See `LICENSE`.
