# Generalization of Machine Learning Models for PFAS Rejection by NF and RO Membranes

Code and results for a study-level re-evaluation of machine learning models that predict PFAS rejection by nanofiltration and reverse osmosis membranes.

The models are trained on the literature dataset of Tomsovic et al. (2026), which covers 2,424 rejection measurements from 61 studies, 112 membranes and 37 PFAS after the scope of the original study is applied.

## Repository layout

~~~
src/                 configuration, shared metrics and plot style
notebooks/           run in order
data/raw/            source dataset (download, see below)
data/external/       membrane datasheet values
data/processed/      written by notebook 01
models/              trained models
results/             metrics, predictions, tuned settings, statistics and XAI outputs
tables/              CSV tables behind the manuscript tables
figures/             written by the notebooks
~~~

| Notebook | Content |
|---|---|
| `01_data_preparation` | column harmonization, scope of the original study, target, duplicates, missing values and fixed cross-validation folds |
| `02_eda_lab_variability` | dataset overview (Fig. 2) and lab-to-lab variability for the same membrane and PFAS |
| `03_validation_audit` | random, cluster, leave-study-out, leave-membrane-out and leave-PFAS-out validation of XGBoost, the original AFT model, Random Forest and Ridge (Fig. 3) |
| `04_membrane_descriptors` | membrane class, material and datasheet descriptors (MWCO, NaCl and MgSO4 rejection) under random, leave-study-out and leave-membrane-out validation (Fig. 4) |
| `05_few_shot_calibration` | correction of leave-study-out predictions with 1 to 10 measurements from the new study (Fig. 5) |
| `06_tabpfn` | TabPFN under the five validation schemes and in the few-shot setting (Fig. 5b). Run on Google Colab with a GPU; requires `tabpfn==9.2.0` and a Prior Labs API key |
| `07_prediction_intervals` | row-level and study-level conformal prediction intervals for unseen studies (Fig. 6) |
| `08_explainability` | TreeSHAP importance under random and leave-study-out folds, and descriptors as study fingerprints (Fig. 7) |
| `09_statistical_tests` | cluster-bootstrap intervals and Wilcoxon tests over studies for all main comparisons (Fig. S4) |
| `10_paper_figures` | final manuscript figures in `figures/paper/` and manuscript tables |

## Data

The dataset is published as Supporting Information of Tomsovic, Y., Gu, S., Doudrick, K., and Straub, A. P. Mechanistic Insights into PFAS Rejection in Nanofiltration and Reverse Osmosis from Data-Driven Analysis. Environ. Sci. Technol. 2026, 60, 13711 to 13723. [doi:10.1021/acs.est.6c02287](https://doi.org/10.1021/acs.est.6c02287). Download `es6c02287_si_002.xlsx` into `data/raw/`. The file is not redistributed here.

## Setup

Python 3.11 is required.

~~~
pip install -r requirements.txt
~~~

Run the notebooks from the `notebooks/` folder in order. All paths are set in `src/config.py`.

## License

The code is released under the MIT License.
