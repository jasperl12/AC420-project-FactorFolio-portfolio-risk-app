# FactorFolio - Concepts & Help page (final project requirement 4)
# Tab 1 explains the key financial and accounting concepts the app uses, one card per concept: plain
# English, the formula, a worked example, where it shows up in FactorFolio and the lecture it comes from
# (text in core/concepts.py). Tab 2 has hints and help for using the app. Layout follows the Lecture 14
# streamlit_app.py (st.tabs, st.expander); st.latex shows the formulas.
import pandas as pd
import streamlit as st

from core import concepts

st.set_page_config(page_title="Concepts & Help | FactorFolio", layout="centered")
st.title("Concepts & Help")
st.write("New to investing? Every idea FactorFolio uses is explained here in plain English, with its formula, "
         "an example and where to find it in the app. The second tab shows how to use the app.")

learn, help_tab = st.tabs(["Key concepts", "How to use FactorFolio"])

# ---------- Tab 1: key concepts ----------
with learn:
    query = st.text_input("Search concepts", placeholder="beta, P/E, Altman, Sharpe...",
                          help="Searches the names and explanations. Leave it empty to see every concept.")
    words = query.strip().lower()

    def matches(c):
        text = " ".join([c["name"], c["group"], c["plain"], c["example"], c["where"]]).lower()
        return all(w in text for w in words.split())

    shown = [c for c in concepts.CONCEPTS if matches(c)]
    if not words:
        st.info("**Start here:** " + ", ".join(concepts.START_HERE) + ". These five explain most of the homepage.",
                icon=":material/school:")
    st.caption(f"Showing {len(shown)} of {len(concepts.CONCEPTS)} concepts.")
    if not shown:
        st.write("No concept matches that search. Try a shorter word, like \"beta\" or \"value\".")

    for group in concepts.GROUPS:
        group_items = [c for c in shown if c["group"] == group]
        if not group_items:
            continue
        st.subheader(group)
        for c in group_items:
            # open the cards automatically when the user searched, so the answer is visible right away
            with st.expander(c["name"], expanded=bool(words)):
                st.write(c["plain"])
                for line in c["formula"] or []:
                    st.latex(line)
                st.markdown(f"**Example:** {c['example']}")
                st.markdown(f"**In FactorFolio:** {c['where']}")
                st.caption(f"From AC420: {c['lecture']}")
                with st.container(horizontal=True):
                    for path, label in c["pages"]:
                        st.page_link(path, label=f"Open {label}", icon=":material/arrow_forward:")

# ---------- Tab 2: how to use the app ----------
with help_tab:
    st.subheader("Quick start")
    st.markdown(
        "1. On the **Portfolio Builder** (the homepage), set how much you'd invest, for how many years, and your "
        "comfort with risk.\n"
        "2. Click **Edit stocks** to type your stocks and their weights (up to 15). A sample portfolio is loaded "
        "so you can explore first.\n"
        "3. Read the four cards at the top: your **risk score**, what your money could grow to compared with SPY, "
        "your **Sharpe ratio**, and whether your stocks look underpriced or overpriced. The line under them says "
        "whether the score fits your comfort level.\n"
        "4. Click **What does this mean?** on any card for the explanation, and try the **Bear / Base / Bull** "
        "buttons on the growth chart.\n"
        "5. If your score doesn't fit, click an **Add** button to try a suggested stock, or use the pages in the "
        "sidebar to dig deeper.")

    st.subheader("What each page is for")
    st.table(pd.DataFrame([
        ["Portfolio Builder", "Build your portfolio and see the answer at a glance",
         "Risk score, growth vs. SPY, fair value, Add buttons"],
        ["Risk Deep Dive", "See the math behind your risk score",
         "Score by part, CAPM scatterplot, Fama-French style, Altman Z"],
        ["Projections & Valuation", "Test your own assumptions",
         "All three scenarios, worst / most likely / best case, DCF and peer comparables"],
        ["Stock Ideas", "Browse stocks that would balance your risk", "Filters, risk vs. upside chart, multi-select Add"],
        ["Data Check", "Look at the raw data before trusting the results",
         "Hygiene checklist, raw returns, boxplot, where each number comes from"],
        ["Concepts & Help", "Learn the ideas behind the app (this page)", "Plain-English cards with formulas and examples"],
    ], columns=["Page", "Use it to", "Look for"]), hide_index=True, border="horizontal")   # st.table wraps long text

    st.subheader("Tips")
    st.markdown(
        "- **Editing your stocks:** click a cell to type, add a row with the empty row at the bottom, and delete "
        "a row by selecting it (the box on its left) and clicking the trash icon. Use Yahoo Finance symbols, "
        "for example BRK-B for Berkshire Hathaway class B.\n"
        "- **Weights that don't add to 100%:** the app rescales them automatically; click **Normalize to 100%** "
        "to fix the table itself.\n"
        "- **Add buttons** put a stock in at 10% and scale your other stocks down to make room. You can undo it "
        "in Edit stocks.\n"
        "- **Your inputs follow you:** the portfolio and settings carry over to every page while the tab is open.\n"
        "- **Text size:** use **-** and **+** next to the title (or in the sidebar) to make text and charts "
        "smaller or bigger, from 70% to 200%. Click the percentage to go back to 100%.\n"
        "- **Dark mode:** the switch next to the title reloads the page in the other theme and keeps your inputs.\n"
        "- **Hover over charts** to see exact numbers, and over the small ? icons for short explanations.")

    st.subheader("If something looks wrong")
    st.markdown(
        "- **A stock was left out:** the ticker wasn't found on Yahoo Finance or has less than 36 months of "
        "history. Check the spelling, or see the Data Check page.\n"
        "- **A fair value shows n/a:** the company has negative or missing earnings forecasts, its cost of equity "
        "is below its long-term growth (the DCF formula breaks), or there aren't enough similar companies to "
        "compare. The Projections & Valuation page says which.\n"
        "- **A note says numbers come from a backup:** Yahoo Finance sometimes refuses requests from the app's "
        "server, so FactorFolio uses forecasts and statements saved on the date shown.\n"
        "- **The first load is slow:** the app downloads prices and runs every regression, then remembers the "
        "results for a day.\n"
        "- **The app says it's asleep:** free Streamlit apps sleep when nobody visits for a while. Click the "
        "button to wake it up; it takes about a minute.")

    st.subheader("Common questions")
    faq = [
        ("Is this investment advice?",
         "No. FactorFolio is a class project for learning. Labels like \"looks underpriced\" are checks, never "
         "buy or sell signals."),
        ("Why does everything compare with SPY?",
         "SPY is a fund that holds the S&P 500, so it shows what you'd get by simply buying the whole market. "
         "Comparing with it tells you what your own stock choices add or cost."),
        ("Why doesn't a high Sharpe ratio lower my risk score?",
         "The score measures risk, not past rewards. The Sharpe ratio is shown for information, but Lecture 18 "
         "showed a high past Sharpe ratio doesn't predict a high future one."),
        ("Why did my score change since yesterday?",
         "Prices update every day and a new month of returns is added each month, so betas and volatility shift a "
         "little over time."),
        ("Can I save my portfolio?",
         "Not between visits. It stays while the browser tab is open, including when you switch pages or themes."),
    ]
    for q, a in faq:
        with st.expander(q):
            st.write(a)

st.caption("For education only, not investment advice.")
