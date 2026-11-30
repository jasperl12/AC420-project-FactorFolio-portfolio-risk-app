"""
Text for the Concepts & Help page (final project requirement 4: explanations of the key financial and
accounting concepts used in the app, plus hints and help for using it).

Each concept has a plain-English explanation, its formula (LaTeX, shown with st.latex), a worked example,
where it shows up in FactorFolio, and the AC420 lecture it comes from. The numbers match the app's code
(core/models.py, scoring.py, projections.py and valuation.py) and the known-answer tests.
"""

RISK_DEEP_DIVE = ("app_pages/1_Risk_Deep_Dive.py", "Risk Deep Dive")
PROJECTIONS = ("app_pages/2_Projections_and_Valuation.py", "Projections & Valuation")
STOCK_IDEAS = ("app_pages/3_Stock_Ideas.py", "Stock Ideas")
DATA_CHECK = ("app_pages/4_Data_Check.py", "Data Check")

START_HERE = ["Return", "Volatility (standard deviation)", "Beta and the CAPM", "R-squared and diversification",
              "The FactorFolio risk score"]

CONCEPTS = [
    # ---------- Risk and return basics ----------
    {"group": "Risk and return basics", "name": "Return",
     "plain": "How much an investment gained or lost over a period, as a percentage of what you paid. "
              "It includes dividends, not just the price change.",
     "formula": [r"R_t = \dfrac{P_t - P_{t-1} + D_t}{P_{t-1}}"],
     "example": "A stock goes from \\$100 to \\$103 in a month and pays a \\$1 dividend: (103 - 100 + 1) / 100 = 4%.",
     "where": "Every model in FactorFolio starts from monthly returns. Yahoo's adjusted prices already include "
              "dividends, and the raw returns are on the Data Check page.",
     "lecture": "Lecture 12 (holding period return)", "pages": [DATA_CHECK]},
    {"group": "Risk and return basics", "name": "Risk-free rate",
     "plain": "The return on an investment with almost no risk, like a U.S. government bond. Any risky "
              "investment should be expected to earn more than this.",
     "formula": None,
     "example": "If the 30-year Treasury yield is 4.7%, a stock is only worth the risk if you expect more than 4.7% a year.",
     "where": "Projections and the cost of equity use today's 30-year Treasury yield (Yahoo's ^TYX). The "
              "regressions and the Sharpe ratio use the monthly risk-free rate from the Fama-French data.",
     "lecture": "Lectures 12, 13 and 15", "pages": [PROJECTIONS]},
    {"group": "Risk and return basics", "name": "Excess return",
     "plain": "The part of a return above the risk-free rate: what you earned for taking risk.",
     "formula": [r"\text{Excess return} = R - R_f"],
     "example": "A month with a 1.2% return when the monthly risk-free rate is 0.4% has a 0.8% excess return.",
     "where": "The CAPM and Fama-French regressions and the Sharpe ratio all use excess returns. Data check 10 "
              "makes sure the market factor (already an excess return) isn't adjusted twice.",
     "lecture": "Lectures 12 and 13", "pages": [DATA_CHECK]},
    {"group": "Risk and return basics", "name": "Volatility (standard deviation)",
     "plain": "How much returns typically swing up and down. Bigger swings mean a bumpier ride.",
     "formula": [r"\sigma = \sqrt{\dfrac{\sum_{t=1}^{n} (R_t - \bar{R})^2}{n - 1}}"],
     "example": "A monthly volatility of 6% means a typical month is roughly 6% above or below the average month.",
     "where": "Volatility is 25% of the risk score. It's the std row in the Data Check summary statistics.",
     "lecture": "Lectures 1 to 3 (describe())", "pages": [DATA_CHECK, RISK_DEEP_DIVE]},
    {"group": "Risk and return basics", "name": "Equity risk premium (ERP)",
     "plain": "The extra yearly return investors expect from stocks over the risk-free rate, as payment for "
              "taking stock market risk.",
     "formula": [r"\text{Expected market return} = R_f + ERP"],
     "example": "With a 4.5% risk-free rate and a 5.7% premium, the market is expected to return 10.2% a year.",
     "where": "FactorFolio uses 5.7% for the base case market return and for each stock's cost of equity.",
     "lecture": "Lecture 15", "pages": [PROJECTIONS]},

    # ---------- Market risk models ----------
    {"group": "Market risk models", "name": "Regression (OLS)",
     "plain": "A way to draw the best straight line through a cloud of points. Ordinary least squares picks the "
              "line that makes the squared misses as small as possible. The slope and intercept describe the line.",
     "formula": [r"\min_{\alpha,\,\beta} \; \sum_t \left(y_t - \alpha - \beta x_t\right)^2"],
     "example": "In FactorFolio y is a stock's monthly excess return and x is the market's, so the slope is beta.",
     "where": "Every CAPM and Fama-French result comes from statsmodels' sm.OLS with sm.add_constant (without the "
              "constant there would be no alpha). The CAPM tab draws the line on a scatterplot.",
     "lecture": "Lecture 12", "pages": [RISK_DEEP_DIVE]},
    {"group": "Market risk models", "name": "Beta and the CAPM",
     "plain": "Beta measures how much a stock moves with the stock market. 1 means it moves like the market, "
              "above 1 more, below 1 less. The Capital Asset Pricing Model (CAPM) says a stock's expected return "
              "rises with its beta.",
     "formula": [r"R - R_f = \alpha + \beta\,(R_m - R_f) + e", r"E(R) = R_f + \beta\,(E(R_m) - R_f)"],
     "example": "With a beta of 1.2, if the market rises 10% the stock typically rises about 12%. With a 4.5% "
                "risk-free rate and 5.7% premium, its expected return is 4.5% + 1.2 × 5.7% = 11.3%.",
     "where": "Market risk (beta) is 40% of the risk score. Beta also drives the bear, base and bull projections "
              "and each stock's cost of equity.",
     "lecture": "Lecture 12 (regression) and Lecture 14 (prediction)", "pages": [RISK_DEEP_DIVE, PROJECTIONS]},
    {"group": "Market risk models", "name": "Alpha and p-values",
     "plain": "Alpha is the regression's intercept: the average return the market doesn't explain. A p-value "
              "says how likely a result this big would be by pure luck. Below 0.05, we call it significant.",
     "formula": [r"\text{alpha counts only if } p < 0.05"],
     "example": "An alpha of 0.3% a month with a p-value of 0.40 isn't significant: it could easily be luck.",
     "where": "The CAPM tab and Each stock tab label every alpha. Projections leave alpha out unless you turn it "
              "on, because past alpha may not repeat.",
     "lecture": "Lectures 12 and 17", "pages": [RISK_DEEP_DIVE, PROJECTIONS]},
    {"group": "Market risk models", "name": "R-squared and diversification",
     "plain": "R-squared is the share of a stock's ups and downs explained by the market. The rest (1 - R-squared) "
              "is company-specific risk, which you can spread away by owning different kinds of companies.",
     "formula": [r"\text{Var}(R) = \beta^2\,\text{Var}(R_m) + \text{Var}(e)",
                 r"\text{Firm-specific share} = 1 - R^2"],
     "example": "An R-squared of 0.45 means 45% of the swings come from the market and 55% from the company itself.",
     "where": "The firm-specific share is 20% of the risk score (diversification). The CAPM tab shows the risk "
              "split as a pie chart, and the allocation card shows your sectors.",
     "lecture": "Lectures 12 and 13", "pages": [RISK_DEEP_DIVE]},
    {"group": "Market risk models", "name": "Fama-French 3-factor model",
     "plain": "Adds two more factors to the CAPM: SMB (small minus big companies) and HML (high minus low "
              "book-to-market, value minus growth). A positive s means the stock acts like a small company; a "
              "positive h means it acts like a value company.",
     "formula": [r"\begin{aligned} R - R_f = {} & \alpha + \beta\,(R_m - R_f) \\ & + s\,SMB + h\,HML + e \end{aligned}"],
     "example": "A stock with s = -0.3 and h = -0.4 behaves like a large growth company, such as a big tech stock.",
     "where": "The CAPM tab compares CAPM and Fama-French results, the Style tab maps s and h, and Projections "
              "can use the Fama-French model instead of the CAPM.",
     "lecture": "Lecture 13", "pages": [RISK_DEEP_DIVE, PROJECTIONS]},
    {"group": "Market risk models", "name": "Confidence interval for beta",
     "plain": "Beta is an estimate from 60 months of data, not a known fact. The 95% confidence interval is the "
              "range where the true beta most likely sits, about 2 standard errors either side of the estimate.",
     "formula": [r"\beta \pm t_{0.975} \times SE(\beta) \;\approx\; \beta \pm 2\,SE(\beta)"],
     "example": "A beta of 1.2 with a standard error of 0.1 gives a range of about 1.0 to 1.4.",
     "where": "The worst, most likely and best case on the growth card and the Projections tab run each scenario "
              "with the low, estimated and high beta. It's the [0.025, 0.975] columns of model.summary().",
     "lecture": "Lectures 12, 13 and 17 (regression output)", "pages": [PROJECTIONS]},

    # ---------- Performance ----------
    {"group": "Performance", "name": "Sharpe ratio",
     "plain": "Extra return earned per unit of risk taken. Higher means more reward for each bump along the way.",
     "formula": [r"\text{Sharpe} = \dfrac{\text{mean}(R - R_f)}{\text{std}(R - R_f)}",
                 r"\text{Yearly} = \text{Monthly} \times \sqrt{12}"],
     "example": "A monthly Sharpe ratio of 0.2 is about 0.2 × 3.46 = 0.69 a year.",
     "where": "The third KPI card, the CAPM tab and Stock Ideas show it. It's never part of the score or the "
              "rankings, because a high past Sharpe ratio doesn't predict a high future one.",
     "lecture": "Lecture 18", "pages": [RISK_DEEP_DIVE, STOCK_IDEAS]},

    # ---------- Accounting and valuation ----------
    {"group": "Accounting and valuation", "name": "Financial statements",
     "plain": "The balance sheet lists what a company owns (assets), owes (liabilities) and what's left for "
              "owners (equity). The income statement shows sales (revenue) and profits, like EBIT (earnings before "
              "interest and taxes). Working capital is short-term assets minus short-term debts. Retained earnings "
              "are profits kept in the business over the years.",
     "formula": [r"\text{Assets} = \text{Liabilities} + \text{Equity}",
                 r"\begin{aligned} & \text{Working capital} \\ & = \text{Current assets} \\ & \quad - \text{Current liabilities} \end{aligned}"],
     "example": "A company with \\$50B of current assets and \\$30B of current liabilities has \\$20B of working capital.",
     "where": "These items feed the Altman Z-score (Health tab) and the price-to-book check (Style tab).",
     "lecture": "Lectures 3 and 10", "pages": [RISK_DEEP_DIVE]},
    {"group": "Accounting and valuation", "name": "Altman Z-score",
     "plain": "A score that combines five accounting ratios to flag companies at risk of financial distress. "
              "Above 2.99 is the safe zone, 1.80 to 2.99 the grey zone, below 1.80 distress.",
     "formula": [r"\begin{aligned} Z = {} & 1.2\,T_1 + 1.4\,T_2 + 3.3\,T_3 \\ & + 0.6\,T_4 + 0.99\,T_5 \end{aligned}",
                 r"\begin{aligned} T_1 &= \text{Working capital} \,/\, \text{Assets} \\ T_2 &= \text{Retained earnings} \,/\, \text{Assets} \\ T_3 &= \text{EBIT} \,/\, \text{Assets} \\ T_4 &= \text{Equity market value} \,/\, \text{Liabilities} \\ T_5 &= \text{Sales} \,/\, \text{Assets} \end{aligned}"],
     "example": "General Motors scored about 0.67 in 2007, deep in the distress zone, before its 2009 bankruptcy.",
     "where": "Financial health is 15% of the risk score: safe 0 points, grey 50, distress 100, weighted by how much "
              "you own. Banks, insurers, utilities and real estate are left out, since the model was built for "
              "manufacturing firms.",
     "lecture": "Lecture 10", "pages": [RISK_DEEP_DIVE]},
    {"group": "Accounting and valuation", "name": "Earnings per share (EPS) and analyst forecasts",
     "plain": "EPS is the company's profit divided by its number of shares. Analysts publish forecasts of EPS for "
              "this year and next year.",
     "formula": [r"EPS = \dfrac{\text{Net income}}{\text{Shares outstanding}}"],
     "example": "\\$10B of profit and 2B shares is \\$5 of EPS.",
     "where": "The DCF and peer comparables use the analyst forecasts for this year and next (Yahoo's eps_trend "
              "table), live or from the dated backup.",
     "lecture": "Lectures 15 and 16", "pages": [PROJECTIONS]},
    {"group": "Accounting and valuation", "name": "Cost of equity",
     "plain": "The yearly return shareholders require for owning a stock, based on its risk. It's the rate used to "
              "discount future earnings back to today.",
     "formula": [r"r_e = R_f + \beta \times ERP"],
     "example": "With a 4.5% risk-free rate, a beta of 1.1 and a 5.7% premium: 4.5% + 1.1 × 5.7% = 10.8%.",
     "where": "Each stock's DCF uses its own cost of equity from FactorFolio's regression beta.",
     "lecture": "Lecture 15", "pages": [PROJECTIONS]},
    {"group": "Accounting and valuation", "name": "DCF valuation",
     "plain": "Discounted cash flow: a stock is worth today's value of its future earnings. FactorFolio uses this "
              "year's and next year's EPS, then assumes earnings grow slowly forever (2%, 3% or 4%).",
     "formula": [r"\begin{aligned} P_0 = {} & \frac{EPS_1}{1 + r_e} + \frac{EPS_2}{(1 + r_e)^2} \\ & + \frac{EPS_2\,(1 + g)}{(1 + r_e)^2\,(r_e - g_{LT})} \end{aligned}",
                 r"g = \frac{EPS_2}{EPS_1} - 1"],
     "example": "Coca-Cola in the Lecture 15 notebook: a 7.11% cost of equity gives a value of \\$85.91 a share.",
     "where": "The DCF tab and the fair-value range. It only works when the cost of equity is above long-term "
              "growth; otherwise the stock is left out with the reason shown.",
     "lecture": "Lectures 15 and 16", "pages": [PROJECTIONS]},
    {"group": "Accounting and valuation", "name": "P/E ratio and peer comparables",
     "plain": "The price-to-earnings ratio says how many dollars investors pay for each dollar of earnings. Peer "
              "comparables value a stock at the P/E that similar companies trade at.",
     "formula": [r"P/E = \frac{\text{Price}}{EPS_2}",
                 r"\begin{aligned} \text{Comps value} = {} & \text{median peer } P/E \\ & \times EPS_2 \end{aligned}"],
     "example": "If similar companies trade at a median P/E of 25 and the stock's next-year EPS is \\$3, the "
                "comps value is 25 × \\$3 = \\$75.",
     "where": "The Peer comparables tab uses up to 6 S&P 100 stocks in the same industry with the closest beta. "
              "The median is used because one outlier peer can swing a mean (the Amazon example in class).",
     "lecture": "Lectures 16 and 17", "pages": [PROJECTIONS]},
    {"group": "Accounting and valuation", "name": "Fair-value range and labels",
     "plain": "FactorFolio's two values (DCF and peer comparables) form a range. Prices well below the range "
              "look underpriced, well above look overpriced, otherwise fairly priced.",
     "formula": [r"\begin{aligned} \text{Low} &= \min(\text{DCF}, \text{Comps}) \\ \text{High} &= \max(\text{DCF}, \text{Comps}) \end{aligned}"],
     "example": "A range of \\$75 to \\$86 with a price of \\$70 is more than 5% below the range, so the stock "
                "looks underpriced.",
     "where": "The fair value card and fourth KPI card on the homepage, and the Fair value tab. It's a check, "
              "never a buy or sell signal.",
     "lecture": "Lectures 15 and 16", "pages": [PROJECTIONS]},
    {"group": "Accounting and valuation", "name": "Implied return",
     "plain": "The yearly return that today's price implies, if earnings keep growing at the long-term rate.",
     "formula": [r"\text{Implied return} = \frac{EPS_1}{\text{Price}} + g_{LT}"],
     "example": "EPS of \\$4, a price of \\$100 and 3% growth: 4% + 3% = 7% a year. If the cost of equity is 10%, "
                "the market is asking for less return than the CAPM requires.",
     "where": "The Fair value tab compares each stock's implied return with its cost of equity.",
     "lecture": "Lecture 16", "pages": [PROJECTIONS]},
    {"group": "Accounting and valuation", "name": "Price-to-book (value vs. growth)",
     "plain": "Price divided by the accounting value of equity per share. Low price-to-book stocks are called "
              "value stocks; high ones are growth stocks.",
     "formula": [r"P/B = \frac{\text{Price}}{\text{Book equity per share}}"],
     "example": "A \\$60 stock with \\$40 of book equity per share has a P/B of 1.5.",
     "where": "The Style tab uses it to cross-check each stock's Fama-French value loading (h).",
     "lecture": "Lectures 13 and 16", "pages": [RISK_DEEP_DIVE]},

    # ---------- Data and statistics ----------
    {"group": "Data and statistics", "name": "Percentiles",
     "plain": "The percentile of a value is the share of a group below it. The 25th percentile is the point a "
              "quarter of the values fall below; the 75th, three quarters.",
     "formula": [r"\text{Percentile of } x = \text{share below } x"],
     "example": "A beta riskier than 60 of 66 reference stocks is about the 91st percentile.",
     "where": "Beta, volatility and diversification are each scored as a percentile against 66 S&P 100 stocks. "
              "The bear and bull markets are the 25th and 75th percentiles of yearly market returns since 1927.",
     "lecture": "Lectures 1 to 3", "pages": [RISK_DEEP_DIVE]},
    {"group": "Data and statistics", "name": "Boxplots and the 1.5 × IQR rule",
     "plain": "A boxplot shows the middle half of the data as a box (from Q1 to Q3) with whiskers. Points beyond "
              "1.5 times the box's height (the IQR) from the box are flagged as unusual.",
     "formula": [r"IQR = Q_3 - Q_1", r"\begin{aligned} \text{Low whisker} &= Q_1 - 1.5\,IQR \\ \text{High whisker} &= Q_3 + 1.5\,IQR \end{aligned}"],
     "example": "If Q1 = -2% and Q3 = 4%, the IQR is 6% and any month below -11% or above 13% is flagged.",
     "where": "The Data Check boxplot. Extreme months are flagged, not deleted, because a crash or an earnings "
              "surprise is real risk.",
     "lecture": "Lectures 1 to 3 and 14", "pages": [DATA_CHECK]},
    {"group": "Data and statistics", "name": "Merging on year-month",
     "plain": "Yahoo dates a month on its first day and Ken French on its last trading day. Merging two tables on "
              "the exact date would silently drop months, so FactorFolio merges on year-month and recounts the rows.",
     "formula": None,
     "example": "2026-10-01 (Yahoo) and 2026-10-30 (Ken French) both become 2026-10, so the month is kept.",
     "where": "Data check 5 and 6 on the Data Check page show the row counts before and after the merge.",
     "lecture": "Lecture 17", "pages": [DATA_CHECK]},

    # ---------- FactorFolio's own measures ----------
    {"group": "FactorFolio's own measures", "name": "The FactorFolio risk score",
     "plain": "One number from 0 (safest) to 100 (riskiest) that combines four course measures, each ranked "
              "against 66 large U.S. stocks.",
     "formula": [r"\begin{aligned} \text{Score} = {} & 0.40\,\text{Market} \\ & + 0.25\,\text{Volatility} \\ & + 0.20\,\text{Diversification} \\ & + 0.15\,\text{Health} \end{aligned}"],
     "example": "Part scores of 61, 12, 0 and 8 give 0.40 × 61 + 0.25 × 12 + 0.20 × 0 + 0.15 × 8 = 28.6.",
     "where": "The first KPI card and the gauge. The Score tab breaks it into its parts. SPY scores about 25.",
     "lecture": "Lectures 3, 10, 12 and 13", "pages": [RISK_DEEP_DIVE]},
    {"group": "FactorFolio's own measures", "name": "Comfort levels",
     "plain": "Conservative fits scores 0 to 22, Moderate 22 to 45 and Aggressive 45 to 100. The cutoffs were "
              "calibrated so SPY lands in Moderate.",
     "formula": None,
     "example": "A score of 52 with a Moderate comfort level is riskier than your comfort, so the app suggests "
                "stocks that would bring it down.",
     "where": "The comfort buttons in the control bar, the verdict line under the KPI cards, and the Add buttons.",
     "lecture": "FactorFolio calibration (Step 8)", "pages": [STOCK_IDEAS]},
    {"group": "FactorFolio's own measures", "name": "Bear, base and bull scenarios",
     "plain": "Three versions of next year's stock market: a bad year, a normal year and a good year. After year 1 "
              "both your portfolio and SPY earn the base return.",
     "formula": [r"\begin{aligned} \text{Bear} &\approx 0.2\% \\ \text{Base} &= R_f + 5.7\% \\ \text{Bull} &\approx 26.8\% \end{aligned}",
                 r"V_N = V_0\,(1 + r_1)\,(1 + r_{\text{base}})^{N-1}"],
     "example": "\\$10,000 with a beta of 1.2 grows to about \\$17,100 in 5 years in the base case (4.5% risk-free rate).",
     "where": "The Bear / Base / Bull buttons on the growth card and the Projections tab.",
     "lecture": "Lectures 14 and 15; market history from the Ken French Data Library", "pages": [PROJECTIONS]},
    {"group": "FactorFolio's own measures", "name": "Worst, most likely and best case",
     "plain": "Every scenario is run with the low, estimated and high beta from beta's confidence interval. Most "
              "likely is the base market with the estimated beta; worst and best are the lowest and highest results.",
     "formula": None,
     "example": "\\$10,000 for 5 years with a beta of 1.2 (range 1.0 to 1.4): worst about \\$14,800, most likely "
                "\\$17,100, best \\$21,700.",
     "where": "The line under the growth chart, its \"What does this mean?\" table, and the Projections tab.",
     "lecture": "Lectures 12 and 15", "pages": [PROJECTIONS]},
    {"group": "FactorFolio's own measures", "name": "Balance-your-risk suggestions",
     "plain": "When your score is outside your comfort level, FactorFolio tests every S&P 100 stock you don't own "
              "as a 10% addition and shows the ones that bring your score closest to your range.",
     "formula": [r"R_{\text{test}} = 0.9\,R_{\text{portfolio}} + 0.1\,R_{\text{stock}}"],
     "example": "A KO + JNJ portfolio scoring 20 at Moderate moves to about 25 (inside the range) after adding GM.",
     "where": "The Add buttons under the verdict line and the Stock Ideas page. Ties go to sectors you don't own "
              "yet, then to more fair-value upside. Never ranked by Sharpe ratio.",
     "lecture": "Lecture 12 (portfolio returns, diversification)", "pages": [STOCK_IDEAS]},
]

GROUPS = list(dict.fromkeys(c["group"] for c in CONCEPTS))
