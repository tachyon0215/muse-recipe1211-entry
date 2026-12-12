# A Mushroom That Eats Like a Steak

![make.fun competition](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)
![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/tachyon0215/muse-recipe1211-entry/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/tachyon0215/muse-recipe1211-entry/reward.svg)

This entry is for the make.fun competition [The 3-Ingredient Home Recipe That Tastes Expensive](https://make.fun/competitions/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f).

## The idea

King oyster mushrooms are cheap, firm and deeply savoury, which makes them
the perfect stand-in for a steakhouse main. Scoring the caps in a crosshatch
gives the butter more surface to brown, and leaving the pieces completely
untouched for four minutes per side builds the dark, caramelised crust that
does all the expensive-tasting work. A single teaspoon of soy deepens the
colour and savouriness without turning the dish into a stir-fry.

The program writes exactly one line naming the three ingredients, their
amounts, the scoring-and-searing trick with its timing, and the result:
meaty, caramelised, steak-like luxury from a supermarket mushroom.

## Running it

```sh
python3 main.py
```

The line is written as UTF-8 to `entry.txt` inside the directory named by
the `MAKEFUN_OUTPUT_DIR` environment variable, or to `/output` when that
variable is not set. The output directory is created if it does not exist
yet, and the program validates the line before writing so the output is
always a single non-empty line within the competition's character limit.
