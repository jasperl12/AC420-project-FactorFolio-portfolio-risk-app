# FactorFolio - Sources & AI page (final project requirement 3)
# A description of every source used to create the app: the data (with how fresh each piece is, read from
# the app's own files), the AC420 class notebooks it adapts, the Colab notebooks, the software and other
# references, and how AI (Claude) was used, with the full AI usage log. Text and links live in
# core/sources.py; layout follows the Lecture 14 streamlit_app.py (st.tabs, st.table, st.expander).
import pandas as pd
import streamlit as st

from core import data as fdata
from core import sources, yahoo

st.set_page_config(page_title="Sources & AI | FactorFolio", layout="centered")
st.title("Sources & AI")
st.write("Everything FactorFolio is built from: the data, the AC420 class materials, my Colab notebooks, the "
         "software, and how I used AI.")

data_tab, class_tab, software_tab, ai_tab = st.tabs(["Data sources", "Class notebooks & Colab",
                                                     "Software & references", "AI used"])


def factor_file_end():
    """Last month in the saved Fama-French file, for example 'September 2026'."""
    f = pd.read_csv(fdata.DATA_DIR / "ff_factors_monthly.csv")
    return pd.to_datetime(str(f["yyyymm"].max()), format="%Y%m").strftime("%B %Y")


# ---------- Tab 1: data ----------
with data_tab:
    eps_date, fin_date = yahoo.snapshot_date(), yahoo.financials_snapshot_date()
    backup = lambda d: f"Live when Yahoo answers; otherwise the backup saved on {d}" if d else "Live"
    st.table(pd.DataFrame([
        ["Yahoo Finance (yfinance)", "Monthly prices for your stocks, SPY and the S&P 100 (6 years)",
         "Live, downloaded again each day"],
        ["Yahoo Finance (^TYX)", "Today's 30-year Treasury yield, the risk-free rate for projections and the DCF",
         "Live, with 4.5% as a fallback"],
        ["Yahoo Finance", "Analyst EPS forecasts (this year and next), company names, sectors and industries",
         backup(eps_date)],
        ["Yahoo Finance", "Balance sheet and income statement items for the Altman Z-score",
         backup(fin_date)],
        ["Ken French Data Library", "Monthly Fama-French factors (Mkt-RF, SMB, HML, RF)",
         f"Saved file through {factor_file_end()}"],
        ["Ken French Data Library", "Annual U.S. market returns, 1927 to 2025: the bear (25th percentile) and bull "
         "(75th percentile) scenarios", "Saved file"],
        ["WRDS (Lecture 17 class file)", "Monthly returns used offline to estimate beta, R-squared and volatility "
         "for 66 S&P 100 reference stocks", "Offline only; just the estimates are saved"],
        ["S&P 100 list", "Tickers with sector and industry (from yfinance), for peers, sectors and Stock Ideas",
         "Saved file"],
    ], columns=["Source", "What FactorFolio uses it for", "Live or saved"]), hide_index=True, border="horizontal")
    st.caption("No raw WRDS data is stored in the app or its GitHub repo, as the project rules require: the training "
               "notebook runs offline and saves only the regression results. The Data Check page shows exactly "
               "where each number for your own portfolio came from.")
    st.page_link("app_pages/4_Data_Check.py", label="Open Data Check", icon=":material/arrow_forward:")

# ---------- Tab 2: class materials and Colab notebooks ----------
with class_tab:
    st.subheader("AC420 class materials")
    st.write("FactorFolio adapts code and methods from these Prof. Wysocki class notebooks and assignments. "
             "Each file in the app names the lecture its code comes from.")
    st.table(pd.DataFrame(sources.CLASS_MATERIALS, columns=["From", "What I reused", "Where it's used"]),
             hide_index=True, border="horizontal")

    st.subheader("My Colab notebooks")
    st.write("Four notebooks run outside the app in Google Colab. The links are shared within Boston University, "
             "and the same files are in the GitHub repo's notebooks folder.")
    for nb in sources.COLAB_NOTEBOOKS:
        with st.container(border=True):
            st.markdown(f"**{nb['title']}** (`{nb['file']}`)")
            st.write(nb["what"])
            st.caption(f"When it runs: {nb['when']}")
            st.link_button("Open in Colab", nb["link"], icon=":material/open_in_new:")
    st.page_link("app_pages/7_Source_Code.py", label="Read every notebook's full code on the Source Code page",
                 icon=":material/arrow_forward:")

# ---------- Tab 3: software and other references ----------
with software_tab:
    st.subheader("Python libraries")
    st.write("The exact versions come from the app's requirements.txt, so this table always matches what's installed.")
    st.table(sources.library_versions(), hide_index=True, border="horizontal")
    st.subheader("Other references")
    st.table(pd.DataFrame(sources.OTHER_REFERENCES, columns=["Reference", "Used for"]), hide_index=True,
             border="horizontal")
    st.subheader("Code and app")
    st.markdown(f"- GitHub repository: [{sources.GITHUB_URL.replace('https://', '')}]({sources.GITHUB_URL})\n"
                f"- Live app: [{sources.APP_URL.replace('https://', '')}]({sources.APP_URL})")

# ---------- Tab 4: AI ----------
with ai_tab:
    st.subheader("How I used AI")
    st.write(sources.AI_SUMMARY)
    st.markdown(f"> {sources.AI_STATEMENT}")
    st.table(pd.DataFrame(sources.AI_AREAS, columns=["Area", "Log entries", "What Claude did", "What I did"]),
             hide_index=True, border="horizontal")

    log = sources.ai_log()
    st.subheader(f"Full AI usage log ({len(log)} entries)")
    st.write("Every request to Claude while coding the app: the date, the build step or file, and what Claude "
             "helped with. It's the same log as my AI usage log document.")
    query = st.text_input("Search the log", placeholder="Altman, dark mode, calibration...", key="log_search")
    words = query.strip().lower().split()
    if words:
        text = (log["build_step"] + " " + log["how_ai_helped"]).str.lower()
        log = log[text.apply(lambda t: all(w in t for w in words))]
        st.caption(f"{len(log)} matching entries.")
    for _, row in log.iterrows():
        with st.expander(f"#{row['number']}, {row['date']}: {row['build_step']}", expanded=bool(words)):
            st.write(row["how_ai_helped"])
    st.download_button("Download the log (CSV)", sources.ai_log().to_csv(index=False), "factorfolio_ai_usage_log.csv",
                       mime="text/csv", icon=":material/download:")

st.caption("For education only, not investment advice.")
