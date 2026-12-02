# Data

## Source

Coffee Quality Institute (CQI) reviews, scraped in 2018. This is **real, not synthetic** data.

| File | Rows (approx.) | Where to get it |
|---|---|---|
| `arabica_data_cleaned.csv` | ~1,311 | [jldbc/coffee-quality-database → data/](https://github.com/jldbc/coffee-quality-database/tree/master/data) |
| `robusta_data_cleaned.csv` | ~28 | same as above |
| `merged_data_cleaned.csv` (both species) | ~1,339 | [Kaggle: Coffee Quality Database from CQI](https://www.kaggle.com/datasets/volpatto/coffee-quality-database-from-cqi) |

### Download

Put the CSV(s) in `data/raw/`:

```bash
mkdir -p data/raw
curl -L -o data/raw/arabica_data_cleaned.csv https://raw.githubusercontent.com/jldbc/coffee-quality-database/master/data/arabica_data_cleaned.csv
curl -L -o data/raw/robusta_data_cleaned.csv https://raw.githubusercontent.com/jldbc/coffee-quality-database/master/data/robusta_data_cleaned.csv
```

> **Robusta uses different names for its sensory columns:** `Fragrance...Aroma` → `Aroma`, `Salt...Acid` → `Acidity`, `Bitter...Sweet` → `Sweetness`, `Mouthfeel` → `Body`, `Uniform.Cup` → `Uniformity`. Rename these before concatenating with the Arabica file (the Kaggle merged file has already done this).

---

## Target Variable

| Name | Type | Definition |
|---|---|---|
| `quality_tier` | categorical (3 classes) | **Low / Medium / High**, engineered from `Total.Cup.Points`. Cut-offs: `Low < ___ ≤ Medium < ___ ≤ High` *(team to finalize; compute on the training split only)* |

---

## Data Dictionary

### Identification & origin

| Column | Type | Description | Planned use |
|---|---|---|---|
| `Species` | categorical | Arabica or Robusta | feature (or filter) |
| `Country.of.Origin` | categorical | Country where the beans were grown | feature (one-hot, group rare countries) |
| `Region` | categorical (high cardinality) | Growing region within the country | optional / drop |
| `Farm.Name`, `Lot.Number`, `Mill`, `ICO.Number`, `Company`, `Producer`, `Owner`, `Owner.1` | text / ID | Producer and lot identifiers | **drop** (IDs, not generalizable) |
| `In.Country.Partner` | categorical | CQI partner that graded the sample | optional (possible grader bias) |
| `Certification.Body`, `Certification.Address`, `Certification.Contact` | text | Certifying organisation details | **drop** |

### Processing & physical attributes

| Column | Type | Description | Planned use |
|---|---|---|---|
| `Variety` | categorical | Botanical variety (Caturra, Bourbon, Typica…) | feature (has missing values) |
| `Processing.Method` | categorical | Washed/Wet, Natural/Dry, Pulped natural/honey, Semi-washed, Other | feature |
| `Harvest.Year` | text | Harvest year (inconsistent formats) | clean → numeric year |
| `Grading.Date`, `Expiration` | date | Date graded / certificate expiry | optional / drop |
| `Number.of.Bags` | numeric | Bags in the lot | feature |
| `Bag.Weight` | text | e.g. "60 kg" | clean → numeric kg |
| `Moisture` | numeric (0–1) | Moisture content of green beans | feature |
| `Category.One.Defects` | numeric | Count of primary (major) defects | feature |
| `Category.Two.Defects` | numeric | Count of secondary defects | feature |
| `Quakers` | numeric | Unripe beans that fail to roast | feature |
| `Color` | categorical | Green, Bluish-Green, Blue-Green, None | feature |
| `Altitude` | text | Raw altitude string | **drop** (use the cleaned columns below) |
| `unit_of_measurement` | categorical | m or ft | used when cleaning altitude |
| `altitude_low_meters`, `altitude_high_meters`, `altitude_mean_meters` | numeric | Cleaned altitude in metres | feature (`altitude_mean_meters`; cap outliers) |

### Sensory (cupping) scores ⚠️ target leakage risk

Each one is scored roughly 0–10. **`Total.Cup.Points` is their sum**, so using all of them as inputs leaks the target.

| Column | Description |
|---|---|
| `Aroma` | Smell of the dry and wet coffee |
| `Flavor` | Overall taste intensity and quality |
| `Aftertaste` | Length and quality of flavour after swallowing |
| `Acidity` | Brightness |
| `Body` | Mouthfeel / weight |
| `Balance` | How well flavour, aftertaste, acidity and body work together |
| `Uniformity` | Consistency across the 5 cups tasted |
| `Clean.Cup` | Absence of off-flavours |
| `Sweetness` | Perceived sweetness |
| `Cupper.Points` | Grader's holistic score |
| `Total.Cup.Points` | Sum of the above (0–100) → **source of the target**; never use as a feature |

---

## Known data quality issues (for Q-checks in EDA)

- Missing values in `Variety`, `Processing.Method`, `altitude_*`, `Region`, `Harvest.Year`.
- Altitude outliers (some values entered in feet or typos above 100,000 m).
- Mixed text formats in `Harvest.Year` and `Bag.Weight`.
- At least one record with `Total.Cup.Points = 0`, which should be removed.
- Heavy country imbalance (Mexico, Colombia, Guatemala and Brazil dominate).
- Robusta is only ~2% of rows.
