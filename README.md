Bulgaria's recorded death rate from heart and circulatory disease is more than five times France's, allowing for age. This dataset gives death rates in 35 European countries and the EU by cause, for men and women, each year since 2013: heart disease, cancers, dementia, accidents and about 30 more.

Updated annually, when Eurostat adds a year. The latest figures are for 2023.

## What stands out

- **East and west differ most on heart disease.** In 2023 heart and circulatory disease killed 923 people per 100,000 in Bulgaria, 787 in Romania and 451 in Poland, against 163 in France and 200 in Spain.
- **Heart deaths are falling.** The EU rate went from 404 per 100,000 in 2013 to 313 in 2023, a fall of more than a fifth. Cancer fell by about a tenth, from 261 to 233.
- **In six countries cancer now kills at a higher rate than heart and circulatory disease:** Belgium, Denmark, France, the Netherlands, Norway and Spain. In 2013 it did in three of them.
- **Hungary has the highest cancer rate,** 316 per 100,000, and the highest for lung cancer, 80. In Sweden the lung cancer rate is 32.
- **Men die at higher rates.** Across the EU the rate for heart and circulatory disease is 378 for men and 262 for women. For cancer it is 303 and 184.

## Data

- `data/main-causes.csv`: one row per country and year, with the rate for all causes and seven main ones. Start here.
- `data/causes.csv`: the rate for 34 causes and the total, by country, year and sex. `part_of` names the wider group a cause sits in, so don't add up a group and its parts.

Rates are deaths per 100,000 people, adjusted for age. That means they are what the rate would be if every country had the same mix of ages, so an old country and a young one can be compared. They count people who lived in the country.

## Caveats

- **A rate is not a share of deaths.** Because of the age adjustment, these figures can't tell you what part of all deaths a cause makes up.
- **Countries record causes differently, heart deaths included.** France puts more deaths than most under unknown or unclear causes (41 per 100,000, against 27 in the EU), so its heart rate is probably too low. The gap with Bulgaria is real, but its exact size is uncertain. For dementia and Alzheimer's together the rate is 102 in the Netherlands and 1 in Bulgaria, a gap far too wide to be only about illness.
- **Some deaths have no clear cause.** In Georgia the rate for unknown or unclear causes is 343, about a quarter of its total, so its other rates are too low. It is 66 in Poland and 27 in the EU.
- **We start in 2013.** Eurostat's EU rates for 2011 and 2012, and Croatia's for 2012, are far below those before or after, and the Netherlands began coding causes by computer in 2013.
- **Covid-19 is in the total only.** Deaths from it raised the all-causes rate from 2020, most of all in 2020 to 2022.
- **Some definitions differ.** Eurostat marks Türkiye's figures in every year, and Hungary's and Croatia's for 2013, as using a different definition. Türkiye counted everyone who died in the country up to 2017 and only residents since, and its rate for unclear causes has risen a lot. Don't read its changes over time as real trends.
- **Small countries jump about.** Liechtenstein has about 40,000 people, so a few deaths change its rates.
- **Not every country is here.** Moldova starts in 2022 and Georgia in 2023. Eurostat has no figures since 2013 for North Macedonia, Albania, Montenegro, Bosnia and Herzegovina or Ukraine. We left out the United Kingdom, because Eurostat doesn't allow commercial reuse of figures for countries outside the EU, its candidates and the European Free Trade Association.

The data doesn't show why rates differ.

## Source and licence

Source: Eurostat, [causes of death, standardised death rate](https://ec.europa.eu/eurostat/databrowser/view/hlth_cd_asdr2/default/table?lang=en) (table hlth_cd_asdr2), retrieved 23 December 2026. The definitions are in Eurostat's [reference metadata](https://ec.europa.eu/eurostat/cache/metadata/en/hlth_cdeath_sims.htm).

Licence: free to reuse with credit. [Eurostat's notice](https://ec.europa.eu/eurostat/help/copyright-notice) says: "Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged." The rates are as published. We chose the causes, gave them plain names, and added dementia and Alzheimer's disease together in `main-causes.csv`. Eurostat is not responsible for this version. DataHub's own work is offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/europe-causes-of-death/blob/main/.github/workflows/update.yml) downloads the table on the 16th of March, June, September and December. The build stops if a cause disappears, the layout changes or countries go missing. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
