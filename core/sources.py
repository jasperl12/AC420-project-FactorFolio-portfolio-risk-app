"""
Text for the Sources & AI page (final project requirement 3: a description of all sources used to create
the app, including any AI used) and the Colab notebook links shared with Boston University, which the
Source Code page also uses.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
GITHUB_URL = "https://github.com/jasperl12/AC420-project-FactorFolio-portfolio-risk-app"
APP_URL = "https://ac420-factorfolio-jasperlin.streamlit.app"

# The four Colab notebooks (copies of the files in notebooks/, shared within Boston University)
COLAB_NOTEBOOKS = [
    {"file": "training_wrds.ipynb", "title": "Training on WRDS data (offline)",
     "link": "https://colab.research.google.com/drive/1wAYPp2s7b6xZ1c_pmuwACNRo-fas0Tel?usp=sharing",
     "what": "Runs the CAPM and Fama-French regressions for the S&P 100 on the Lecture 17 WRDS class file and saves "
             "only the estimates (sp100_estimates.csv), plus the bear, base and bull market returns since 1927.",
     "when": "Once, to build the reference data. The raw WRDS data never goes into the app or the repo."},
    {"file": "known_answer_tests.ipynb", "title": "Known-answer tests",
     "link": "https://colab.research.google.com/drive/147SXJRyy0j9tLhHdi94P5Vtdd9k-y7XJ?usp=sharing",
     "what": "Imports the app's own core/ code and checks it against answers from class: CAPM and Fama-French "
             "(Lectures 12, 13 and 17), the Coca-Cola DCF (\\$85.91), comparables, projections, GM's Altman Z "
             "(0.67), the Sharpe ratio examples and the beta range.",
     "when": "After every change to the calculations. All 10 tests pass."},
    {"file": "calibration.ipynb", "title": "Calibrating the risk score",
     "link": "https://colab.research.google.com/drive/1K9-8vgr7dE8a5g_z6kSHagtDQfxLSC7y?usp=sharing",
     "what": "Scores test portfolios (SPY, all utilities, three tech stocks, NVDA alone and others) to set the "
             "comfort band cutoffs, and checks that a suggestion moves an out-of-band portfolio toward its band.",
     "when": "Once, to choose the 22 and 45 cutoffs (Build Guide Step 8)."},
    {"file": "yahoo_backup.ipynb", "title": "Saving the Yahoo Finance backups",
     "link": "https://colab.research.google.com/drive/1l24hucZE9b9SI2AbsVj47I5WdqOYllkw?usp=sharing",
     "what": "Downloads analyst EPS forecasts, company info and financial statements for the S&P 100 and saves "
             "them as dated CSV files, which the app uses when Yahoo refuses requests from Streamlit Cloud.",
     "when": "About once a week, and before a demo."},
]

# What each AC420 class notebook or assignment contributed
CLASS_MATERIALS = [
    ["Lectures 1 to 3", "Data hygiene: inspect rows and columns, describe(), boxplots and the 1.5 × IQR rule",
     "Data Check page, input cleaning, flagged (not deleted) extreme months"],
    ["Lecture 3", "Reading financial statements in Python (ticker.financials, .loc)", "Altman Z-score inputs"],
    ["Lecture 5", "Plotly Express charts", "Every chart in the app"],
    ["Lecture 10", "Altman Z-score and its zones (the GM example)", "Financial health, 15% of the risk score"],
    ["Lectures 12 and 13", "CAPM and Fama-French regressions with statsmodels (MSFT, XOM), risk split, "
     "diversification", "Risk score, Risk Deep Dive, projections"],
    ["Lecture 14 (Assignment #4)", "The Streamlit starter app (st.columns, st.metric, st.tabs), CAPM as a "
     "prediction, outliers are information", "The app's layout, projections"],
    ["Lectures 15 and 16", "DCF valuation with yfinance (eps_trend, price1 formula, 5.7% ERP, 5% band), DCF drills",
     "Fair value, cost of equity, base scenario"],
    ["Lectures 16 and 17", "Peer comparables (P/E loop with try/except and info.get), implied return",
     "Peer comparables, Fair value tab"],
    ["Lecture 17", "WRDS monthly returns, merging on year-month and recounting rows, alpha significance (p < 0.05)",
     "Training notebook, data layer, alpha labels"],
    ["Lecture 18 (Assignment #5)", "Sharpe ratio, overfitting and the \"most important plot in finance\"",
     "Sharpe ratio cards and tables (never used to rank)"],
]

# Libraries: what each one does in FactorFolio (versions come from requirements.txt)
LIBRARY_ROLES = {
    "streamlit": "The web app: pages, inputs, cards, tabs and layout",
    "pandas": "Tables of prices, returns and results; merging and cleaning",
    "numpy": "Math on arrays (square roots, compounding)",
    "statsmodels": "OLS regressions for the CAPM and Fama-French models",
    "plotly": "Interactive charts",
    "matplotlib": "The boxplot on the Data Check page",
    "yfinance": "Live Yahoo Finance prices, Treasury yield, forecasts and statements",
}

OTHER_REFERENCES = [
    ["Streamlit documentation (docs.streamlit.io)", "Layout and widget commands beyond the class starter app: "
     "st.navigation, st.popover, st.segmented_control, bordered st.container, st.metric options, st.context and "
     "st.html (dashboard layout, Dark mode and Text size)"],
    ["Ken French Data Library", "Monthly Fama-French 3 factors and annual U.S. market returns since 1927"],
    ["yfinance documentation", "Download options for monthly prices and the eps_trend table"],
]

AI_STATEMENT = ("I use Claude to help write and debug the app's Python code, one part at a time. Before any "
                "AI-written code goes into the app, I test it in Colab against known answers from the class "
                "notebooks.")

AI_SUMMARY = ("FactorFolio was built with help from Claude, an AI assistant made by Anthropic, used in the Claude "
              "app. Claude wrote and tested most of the code one step at a time, following my proposal and Build "
              "Guide. I chose the idea and the audience, made the modeling and design decisions, supplied the class "
              "files, ran notebooks in Colab, and reviewed every change before it went into the app. Every request "
              "is recorded in the log below.")

# How AI was used, grouped by area (the row numbers point into the full log below). The "What I did" column
# only lists things the log itself says I did.
AI_AREAS = [
    ["Planning and data", "1 to 6",
     "Explained how to get the Ken French factors and the S&P 100 list; wrote and ran the WRDS training notebook "
     "on my class files; wrote the data layer (download, returns, year-month merge, 60-month window) and the ten "
     "data hygiene checks",
     "Chose the idea and the beginner audience, planned the steps in my proposal and Build Guide, and supplied "
     "the class files"],
    ["Regressions and the risk score", "7 to 10, 19 to 22",
     "Wrote the CAPM, Fama-French and Altman Z code from the class notebooks and the four-part risk score, and "
     "checked them against class answers (MSFT beta 1.064, GM's Z of 0.67)",
     "Chose to keep my outline's plan of ranking against single S&P 100 stocks after Claude showed the trade-off; "
     "ran the updated Yahoo backup notebook in Colab"],
    ["Projections and valuation", "11 to 18",
     "Wrote the bear, base and bull projections, the DCF and peer comparables, and the backup plan when Yahoo "
     "refused requests from Streamlit Cloud",
     "Chose the 25th percentile bear case to match my outline; spotted the missing EPS forecasts on the live app "
     "and asked for the fix"],
    ["Suggestions and calibration", "23 to 26",
     "Wrote the 10% test-portfolio suggestions, the Stock Ideas page and the calibration notebook, and laid out "
     "options for the comfort cutoffs",
     "Chose to move the cutoffs to 22 and 45"],
    ["Testing and hand-in prep", "27 to 30",
     "Ran bad-input tests on every page and fixed the crashes it found; recommended how to add the Sharpe ratio; "
     "pinned the library versions",
     "Asked whether to add the Sharpe ratio after Lecture 18 and agreed to keep it out of the score"],
    ["Design and professor feedback", "31 to 34",
     "Built the dashboard layout, Dark mode, the line checkboxes, the range for beta and the text size control",
     "Asked for each change; the beta range and text size came from Prof. Wysocki's check-in feedback"],
    ["Final requirements", "35 to 39",
     "Built the Concepts & Help, Sources & AI and Source Code pages, fixed the code boxes on phones, and updated "
     "the README and my How It Works guide",
     "Made the Colab links, reviewed and approved each page, and spotted the broken line numbers on a phone"],
]


def ai_log():
    """The AI usage log rows (data/ai_usage_log.csv, the same rows as my Word AI usage log)."""
    path = ROOT / "data" / "ai_usage_log.csv"
    return pd.read_csv(path, dtype=str) if path.exists() else pd.DataFrame(
        columns=["number", "date", "build_step", "how_ai_helped"])


def library_versions():
    """Library, version and role, read from requirements.txt so the page always matches what's installed."""
    rows = []
    for line in (ROOT / "requirements.txt").read_text().splitlines():
        line = line.split("#")[0].strip()
        if not line:
            continue
        for sep in ("==", ">=", "<="):
            if sep in line:
                name, version = line.split(sep, 1)
                rows.append([name.strip(), (sep.replace("==", "") + version.strip()),
                             LIBRARY_ROLES.get(name.strip(), "")])
                break
    return pd.DataFrame(rows, columns=["Library", "Version", "What it does in FactorFolio"])
