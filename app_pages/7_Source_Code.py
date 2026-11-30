# FactorFolio - Source Code page (final project requirement 2)
# The full Python source code of the app and of the four Colab notebooks. Every file is read from disk
# while the app runs, so what you see here is always the code the live app is running. Layout follows
# the Lecture 14 streamlit_app.py (st.tabs, st.selectbox); st.code shows the code with line numbers.
import io
import json
import re
import zipfile
from pathlib import Path

import streamlit as st

from core import sources

ROOT = Path(__file__).resolve().parent.parent

# What each file does (files not listed here fall back to the first line of their own description)
ABOUT = {
    "streamlit_app.py": "Homepage (the Portfolio Builder dashboard) and the page navigation",
    "app_pages/1_Risk_Deep_Dive.py": "Risk Deep Dive: the score part by part, CAPM, each stock, style and health",
    "app_pages/2_Projections_and_Valuation.py": "Projections & Valuation: scenarios, worst / most likely / best case, "
                                                 "DCF, peer comparables and fair value",
    "app_pages/3_Stock_Ideas.py": "Stock Ideas: every S&P 100 stock tested as a 10% addition",
    "app_pages/4_Data_Check.py": "Data Check: the hygiene checklist, raw data, boxplot and where each input comes from",
    "app_pages/5_Concepts_and_Help.py": "Concepts & Help: key concepts and how to use the app",
    "app_pages/6_Sources_and_AI.py": "Sources & AI: data, class materials, software and how AI was used",
    "app_pages/7_Source_Code.py": "Source Code: this page",
    "core/data.py": "Downloads prices, builds monthly returns, merges the factors on year-month, runs the data checks",
    "core/models.py": "CAPM and Fama-French regressions, risk split, Sharpe ratio, Altman Z-score",
    "core/scoring.py": "The 0 to 100 risk score, comfort bands and plain-English explanations",
    "core/projections.py": "Bear, base and bull projections, the risk-free rate and the range for beta",
    "core/valuation.py": "DCF, peer comparables, fair-value ranges and labels",
    "core/suggestions.py": "Balance-your-risk suggestions (10% test portfolios)",
    "core/yahoo.py": "Yahoo Finance lookups, refused requests and the dated backups",
    "core/theme.py": "Dark mode, text size and chart colors that follow the theme",
    "core/concepts.py": "Text for the Concepts & Help page",
    "core/sources.py": "Text and links for the Sources & AI page",
    "requirements.txt": "The library versions Streamlit Cloud installs",
}


def app_files():
    """Every code file the app runs, in the order you'd read them: homepage, pages, calculations, settings."""
    files = (["streamlit_app.py"] + sorted(str(p.relative_to(ROOT)) for p in (ROOT / "app_pages").glob("*.py"))
             + sorted(str(p.relative_to(ROOT)) for p in (ROOT / "core").glob("*.py") if p.stat().st_size > 50)
             + ["requirements.txt"])
    return [f for f in files if (ROOT / f).exists()]


def describe(path):
    """A one-line description: from ABOUT, otherwise the file's own first docstring or comment line."""
    if path in ABOUT:
        return ABOUT[path]
    for line in (ROOT / path).read_text().splitlines():
        line = line.strip().strip('"#').strip()
        if line:
            return line[:110]
    return ""


def lines(path):
    """'1 line' or '340 lines'."""
    n = len((ROOT / path).read_text().splitlines())
    return f"{n} line" if n == 1 else f"{n} lines"


def notebook_cells(path):
    """The notes (markdown) and code cells of a Colab notebook, in order."""
    nb = json.loads((ROOT / path).read_text())
    return [(c["cell_type"], "".join(c["source"]).strip()) for c in nb["cells"] if "".join(c["source"]).strip()]


def zip_of_everything():
    """All the app's code files and the four notebooks in one .zip file."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as z:
        for f in app_files() + [f"notebooks/{nb['file']}" for nb in sources.COLAB_NOTEBOOKS]:
            if (ROOT / f).exists():
                z.write(ROOT / f, f"factorfolio/{f}")
    return buffer.getvalue()


st.set_page_config(page_title="Source Code | FactorFolio", layout="centered")
# Code boxes on a phone. 1) Line numbers stay on one line: when a long line of code wrapped, the number
# column was squeezed and "104" broke into "10" over "4". The column now never shrinks, always has room for
# three digits (so the code lines up), and each number sits next to the first row of its line. The extra
# "code" and ".comment" make the rule more specific than Streamlit's own "min-width: 2rem !important".
# 2) Long pieces of code with no spaces (like horizontal_alignment="distribute",) now break onto the next
# row instead of running off the right edge, so nothing needs sideways scrolling.
st.html("""<style>
[data-testid="stCode"] code .linenumber.comment {
  flex-shrink: 0 !important;
  white-space: nowrap !important;
  min-width: calc(3ch + 1.1em) !important;
  align-self: flex-start !important;
}
[data-testid="stCode"] code .linenumber + span {
  min-width: 0 !important;
  overflow-wrap: anywhere !important;
}
</style>""")
st.title("Source Code")
files = app_files()
total = sum(len((ROOT / f).read_text().splitlines()) for f in files)
st.write(f"The full Python code behind FactorFolio: {len(files)} files and {total:,} lines, plus the four Colab "
         "notebooks that run outside the app. Every file is read straight from the app while it runs, so this "
         "page always shows the code the live app is using.")
with st.container(horizontal=True):
    st.link_button("Open the GitHub repository", sources.GITHUB_URL, icon=":material/open_in_new:")
    st.download_button("Download all the code (.zip)", zip_of_everything(), "factorfolio_source_code.zip",
                       mime="application/zip", icon=":material/download:")

app_tab, colab_tab = st.tabs(["App code", "Colab notebooks"])

# ---------- Tab 1: the app's code ----------
with app_tab:
    st.subheader("Map of the code")
    st.caption("The pages only display things; the finance math lives in core/, so the same functions are tested "
               "in the known-answer notebook and reused on every page.")
    # a list (not a table) so it wraps on a phone; file names in `code` style so __init__ isn't read as bold
    st.markdown("\n".join(f"- `{f}` ({lines(f)}): {describe(f)}" for f in files))

    st.subheader("Read the code")
    show_all = st.toggle("Show every file on one page", help="Long: over 4,000 lines. Handy for printing or searching "
                                                             "the whole app with your browser's Find.")
    picked = files if show_all else [st.selectbox("File", files, format_func=lambda f: f"{f}: {describe(f)}")]
    for f in picked:
        text = (ROOT / f).read_text()
        st.markdown(f"**{f}** ({lines(f)}): {describe(f)}")
        st.code(text, language="python" if f.endswith(".py") else "text",
                line_numbers=True, wrap_lines=True)

# ---------- Tab 2: the Colab notebooks ----------
with colab_tab:
    st.write("These notebooks run in Google Colab, not inside the app. The links are shared within Boston "
             "University; below is each notebook's full code and notes, read from the copy in the GitHub repo.")
    titles = {nb["file"]: nb for nb in sources.COLAB_NOTEBOOKS}
    pick = st.selectbox("Notebook", list(titles), format_func=lambda f: f"{f}: {titles[f]['title']}")
    nb = titles[pick]
    with st.container(border=True):
        st.write(nb["what"])
        st.caption(f"When it runs: {nb['when']}")
        st.link_button("Open in Colab", nb["link"], icon=":material/open_in_new:")
    path = f"notebooks/{pick}"
    if not (ROOT / path).exists():
        st.warning(f"{path} isn't in the repo.")
    else:
        cells = notebook_cells(path)
        n_code = sum(kind == "code" for kind, _ in cells)
        st.caption(f"{len(cells)} cells: {n_code} code and {len(cells) - n_code} notes. The outputs (tables and "
                   "results) are in the Colab version.")
        for kind, text in cells:
            if kind == "code":
                st.code(text, language="python", line_numbers=True, wrap_lines=True)
            else:
                # notes are markdown: \$ keeps dollar amounts from being read as math, and headings are made
                # smaller so a notebook's title doesn't dwarf the page
                text = re.sub(r"^(#{1,3}) ", lambda m: "#" * (len(m.group(1)) + 3) + " ", text, flags=re.M)
                with st.container(border=True):
                    st.markdown(text.replace("$", "\\$"))

st.caption("For education only, not investment advice.")
