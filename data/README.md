# Data

**Dataset:** DataCo Smart Supply Chain for Big Data Analysis

**Download from:**
- Kaggle: https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis
- Mendeley Data (original source): https://data.mendeley.com/datasets/8gx2fvg2k6/5

**File used:** `DataCoSupplyChainDataset.csv` (~180,000 rows, 2015–2018). Open with `latin-1` encoding.

**Not in this repo:** the raw CSV is too large and belongs to its authors. Download it and put it in this `data/` folder; `.gitignore` keeps it out of git.

**License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), as listed on the original Mendeley Data page. (The Kaggle copy says CC0: Public Domain. We follow the original, stricter license.)

**Credit:** Constante, Fabian; Silva, Fernando; Pereira, António (2019), "DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS", Mendeley Data, V5, doi: [10.17632/8gx2fvg2k6.5](https://doi.org/10.17632/8gx2fvg2k6.5)

**Changes we made:** removed unused and duplicate columns, trimmed extra spaces, translated country names to English, renamed columns, and added helper columns. `sample_5000.csv` is a random sample of the data.

**In this repo:**
- `DATA_DICTIONARY.md` — what each column means and whether we keep it (Phase 1)
- `sample_5000.csv` — a small random sample for Excel (Phase 1)
