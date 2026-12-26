# Dark Espresso Gourmand

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4.svg)](https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/WuYuanJie-211/black-opium-1226/rank.svg)](https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/WuYuanJie-211/black-opium-1226/reward.svg)](https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)

A kitchen perfumery recipe inspired by Black Opium: a 30g eau de parfum at
20% concentrate, built around roasted coffee bean CO2 and vanilla absolute,
backed by dark patchouli and Atlas cedarwood so the roast stays bitter and
inky rather than syrupy. Jasmine sambac, orange blossom, pear accord, and
pink pepper round out the floral-fruity top.

`main.py` holds the formula as structured data (ingredient grams, steps,
maceration, safety), verifies the concentrate sums to 6.0g and the batch to
30.0g, assembles the recipe text, checks it against the 1-1000 character
UTF-8 gate, and writes it to `/output/entry.txt`.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Pure Python standard library, no dependencies.
