"""Paths and shared settings for the whole project.

Paths are resolved relative to the repository root.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

DATA_RAW = ROOT / "data" / "raw"
DATA_EXT = ROOT / "data" / "external"
DATA_PROC = ROOT / "data" / "processed"

MODELS_DIR = ROOT / "models"

RESULTS_DIR = ROOT / "results"
METRICS_DIR = RESULTS_DIR / "metrics"
PRED_DIR = RESULTS_DIR / "predictions"
PARAMS_DIR = RESULTS_DIR / "params"
STATS_DIR = RESULTS_DIR / "stats"
XAI_DIR = RESULTS_DIR / "xai"
LOGS_DIR = RESULTS_DIR / "logs"

FIG_DIR = ROOT / "figures"
FIG_EDA = FIG_DIR / "eda"
FIG_VALID = FIG_DIR / "validation"
FIG_DESC = FIG_DIR / "descriptors"
FIG_CALIB = FIG_DIR / "calibration"
FIG_XAI = FIG_DIR / "xai"
FIG_PAPER = FIG_DIR / "paper"

TABLES_DIR = ROOT / "tables"

for _d in [DATA_PROC, MODELS_DIR, METRICS_DIR, PRED_DIR, PARAMS_DIR, STATS_DIR,
           XAI_DIR, LOGS_DIR, FIG_EDA, FIG_VALID, FIG_DESC, FIG_CALIB, FIG_XAI,
           FIG_PAPER, TABLES_DIR]:
    _d.mkdir(parents=True, exist_ok=True)

# Input files
RAW_XLSX = DATA_RAW / "es6c02287_si_002.xlsx"
RAW_SHEET = "PFAS_literature_dataset_2b"
DATASHEETS_CSV = DATA_EXT / "membrane_datasheets.csv"

# Files written by 01_data_preparation
CLEAN_CSV = DATA_PROC / "pfas_clean.csv"
MODEL_CSV = DATA_PROC / "pfas_model.csv"
FOLDS_CSV = DATA_PROC / "folds.csv"

# ---------------------------------------------------------------------------
# Experiment settings
# ---------------------------------------------------------------------------
SEED = 42
N_FOLDS = 5

# Same scope as Tomsovic et al. (2026)
MIN_REJECTION = 0.50
MEMBRANE_CLASSES = ["NF", "RO"]

# Identifiers used for grouped validation
GROUPS = {"study": "study_id", "membrane": "membrane", "pfas": "pfas"}

# The 13 descriptors of the original model
FEATURES_BASE = [
    "pwp_lmh_bar", "o_n_ratio", "ph",
    "volume_a3", "dipole_debye", "pka",
    "temp_c", "flux_lmh", "log_feed_conc_ug_l",
    "mono_cation_mm", "di_cation_mm", "tri_cation_mm", "doc_mg_l",
]

TARGET = "logit_rejection"
