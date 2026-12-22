# Covid-N-Unemployment

[Explore the notebook](analysis.ipynb) · [Browse the data](Datasets/) · [Rebuild the chart](chart.py)

Exploratory analysis of India's 2019–2020 unemployment shock during COVID-19 using CMIE monthly estimates. Across the 25 states and union territories with complete January–October 2020 coverage, the equal-weighted mean unemployment rate jumped from **10.1% in March to 23.0% in April**, peaked at **23.4% in May**, and returned to **10.9% in June**.

![Monthly unemployment rates for 25 Indian states and territories in 2020, peaking in May at 23.4% and falling to 8.0% by October](monthly.svg)

Each state or territory carries equal weight in the summary chart above. It describes the unmerged 2020 series directly and does not compute a population-weighted national rate.

## Inside the notebook

| Stage | What it covers |
| --- | --- |
| Clean | Normalize column names, parse dates across platforms, and drop incomplete rows. |
| Merge | Join rural/urban observations with 2020 state estimates and reconcile overlapping metrics. |
| Explore | Track monthly trends, inspect correlations, and compare employment and labour participation. |
| Compare | Break down lockdown impact by state, geographic region, and rural vs. urban area. |

**Data note.** The 2019 rural/urban series begins in May 2019, so April 2019 has no observations. For a strict year-over-year comparison, restrict both years to May and June.

## Reproduce

Generate the summary table and rebuild `monthly.svg` with zero third-party dependencies:

```sh
git clone https://github.com/asvcodes/Covid-N-Unemployment.git
cd Covid-N-Unemployment
python chart.py
```

Run the full exploratory notebook:

```sh
python -m pip install -r requirements.txt
python -m jupyter lab analysis.ipynb
```

## Data and credits

CMIE unemployment estimates shared by [Gokul Raj Kuppan on Kaggle](https://www.kaggle.com/datasets/gokulrajkmv/unemployment-in-india):

- [Rural and urban observations](Datasets/Unemployment%20in%20India.csv) — May 2019 to June 2020
- [State and territory estimates](Datasets/Unemployment_Rate_upto_11_2020.csv) — January to October 2020

[MIT License](LICENSE)
