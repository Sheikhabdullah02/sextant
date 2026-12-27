# Sextant: exploratory data analysis of six datasets

Six well-known datasets, each with one finding that a quick look gets wrong.

![Diamond prices by cut, for all sizes and for one carat](charts/diamonds.png)

## What I found

- **Diamonds:** the worst cut has a higher typical price than the best, $3,282 against $1,810. Compare stones of about one carat and it reverses, $3,888 against $5,418. Badly cut diamonds are simply bigger.
- **Penguins:** across all of them, deeper bills go with lighter birds. Within each species it is the opposite.
- **Cars:** Japanese cars went 30.5 miles per gallon and American ones 20.1. Once weight is allowed for, the gap shrinks from 10.4 to 1.6.
- **Titanic:** third-class women survived more often than first-class men, 50% against 37%.
- **Tips:** bigger bills get bigger tips but a smaller percentage.
- **Red wine:** alcohol goes with higher scores and vinegary acidity with lower ones. Four in five wines score 5 or 6, so there is little to learn about the best.

![Penguin bill depth against weight, by species](charts/penguins.png)

The other charts are in `charts/`.

## Run it

```bash
pip install -r requirements.txt
```

```bash
python sextant.py
```

It downloads the data when it runs.

## Limits

- These are links between measurements, not proof that one causes the other.
- The datasets are small, tidy teaching sets, and some are decades old.
