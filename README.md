# Unemployment in India during COVID-19

[Explore the notebook](UnempEDA.ipynb) · [Browse the data](Datasets/) · [Rebuild the chart](chart.py)

How sharply did unemployment rise in early 2020, and how quickly did it fall? Across 25 states and union territories with observations in every month from January through October, the mean rate rose from **10.1% in March to 23.0% in April**. It stayed high in May (23.4%) and returned to 10.9% in June.

![Monthly unemployment rates for the same 25 states and territories, peaking in May 2020 and falling to 8.0% by October](monthly.svg)

Each state or territory counts equally. This summary uses the original 2020 series directly. It describes the sample and does not estimate a population-weighted national rate or isolate the effect of lockdown.

## Inside the notebook

| Stage | What to look for |
| --- | --- |
| Clean | Strip whitespace from column names, remove incomplete records and parse dates. |
| Join | Match rural and urban records to the state series by state and month. Inspect missing values and duplicate rows. |
| Explore | Compare monthly trends, map patterns in a heatmap and examine employment and labour participation alongside unemployment. |
| Compare | Review the breakdowns by state, geographic region and rural or urban area. |

**Reading the results.** The notebook averages area and state estimates when both exist. That changes the meaning of the area figures, so they can differ from the chart above. The April–June comparison also has no April 2019 observations. For a like-for-like comparison, restrict both years to May and June and match the reporting areas.

## Reproduce the analysis

With Python installed and access to this repository, run the following from a terminal.

~~~sh
git clone https://github.com/asvcodes/CovidUA.git
cd CovidUA
python chart.py
~~~

The chart uses only the Python standard library. To explore the full notebook, create and activate a virtual environment, then run the following from the repository root.

~~~sh
python -m pip install -r requirements.txt "pandas<3" jupyterlab
python -m jupyter lab UnempEDA.ipynb
~~~

Run the cells in order. The original notebook uses Windows paths. On macOS or Linux, replace the backslashes in both CSV paths with forward slashes. The pandas version constraint keeps the older fillna syntax available.

## Data and credits

CMIE unemployment estimates, shared by [Gokul Raj Kuppan on Kaggle](https://www.kaggle.com/datasets/gokulrajkmv/unemployment-in-india).

- [Rural and urban observations](Datasets/Unemployment%20in%20India.csv) cover May 2019 through June 2020.
- [State and territory estimates](Datasets/Unemployment_Rate_upto_11_2020.csv) cover January through October 2020.

[MIT license](LICENSE)
