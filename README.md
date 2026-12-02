# Apakah Semua Air Sama?

[![make.fun](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/c/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/vedreal/apakah-air-sama-01/rank.svg)](https://make.fun/c/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/vedreal/apakah-air-sama-01/reward.svg)](https://make.fun/c/u-coral-stork-91-apakah-semua-air-sama-09b3382a)

Bounty: [Apakah Semua Air Sama?](https://make.fun/c/u-coral-stork-91-apakah-semua-air-sama-09b3382a)

## The entry

> "Semua air sama, sampai kamu bayar: air keran gratis, air galon Rp20 ribu, air hotel Rp30 ribu segelas, padahal isinya tetap H2O."

128 characters. `main.py` writes this one constant line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`),
validates the gate first (1-140 chars, not only whitespace, one
line, UTF-8), then reads the file back to confirm it is byte-exact.
The output is constant, so two runs are byte-identical.

## Why this line: candidate scoring

The line was not the first idea. Six candidates were drafted and
scored 1-5 against each criterion of the kit's judge rubric, in the
judge's own priority order:

1. **On subject** — a one-line answer to whether all water is the
   same and why, with a reason; an off-subject line loses to any
   on-subject one.
2. **Wit** — funny and clever in a way that lands quickly.
3. **Sharpness** — a crisp, penetrating point rather than a vague
   observation.
4. **Clarity** — easy to understand on first read.
5. **Originality** — fresh rather than a familiar water joke or
   copied phrasing.

| # | Candidate | 1 | 2 | 3 | 4 | 5 | Total | Verdict |
|---|-----------|---|---|---|---|---|-------|---------|
| B | "Semua air sama, sampai kamu bayar: air keran gratis, air galon Rp20 ribu, air hotel Rp30 ribu segelas, padahal isinya tetap H2O." | 5 | 4 | 5 | 5 | 4 | **23** | **WINNER** |
| E | "Semua air sama, H2O semua; yang beda cuma labelnya, makanya air botol kecil bisa lebih mahal per liter daripada bensin." | 5 | 4 | 5 | 4 | 5 | 23 | Loser: tied on total, but the petrol comparison needs a per-litre mental calculation and can be doubted; B's prices are recognised instantly |
| D | "Tidak sama: air yang sama diminum orang kaya Rp30 ribu segelas dan orang miskin gratis dari sumur, H2O-nya tidak pernah protes." | 5 | 4 | 5 | 4 | 4 | 22 | Loser: "H2O-nya tidak pernah protes" is a lovely personification, but the rich/poor framing is heavier and the sentence construction is clunkier than B |
| C | "Air itu sama, yang beda cuma nasibnya: ada yang jadi es batu di kafe mahal, ada yang jadi banjir di depan rumahmu." | 4 | 4 | 4 | 4 | 5 | 21 | Loser: the freshest angle, but its "why" is metaphorical (fate), so it risks criterion 1 against a direct answer |
| A | "Tidak. Air laut asin, air sumur berkapur, air galon mahal, air hujan gratis, semuanya H2O tapi nasibnya beda-beda." | 5 | 3 | 4 | 5 | 3 | 20 | Loser: a correct list, but it reads like an inventory, not a joke; no turn, no punchline |
| F | "Tidak. Air hujan turun gratis dari langit, sampai manusia membotolkannya dan menjualnya Rp5.000, itulah bedanya." | 5 | 3 | 4 | 5 | 3 | 20 | Loser: the bottling observation is true but "itulah bedanya" lands flat; the laugh never arrives |

## Why B wins

- **On subject (5):** it answers directly ("semua air sama")
  and gives the reason in the same breath: the difference is
  what you pay for it.
- **Wit (4):** "sampai kamu bayar" is the turn; the reader
  expects a chemistry answer and gets a price list instead.
- **Sharpness (5):** one crisp point, three concrete prices
  (gratis, Rp20 ribu, Rp30 ribu segelas) for the identical
  substance, closed by "padahal isinya tetap H2O".
- **Clarity (5):** every Indonesian reader knows all three
  prices from daily life; nothing needs a second read.
- **Originality (4):** "water is expensive" is a known
  observation, but the three-tier escalation from tap to hotel
  glass, in one breath, is a fresh framing of it.

## License

MIT. See [LICENSE](LICENSE).
