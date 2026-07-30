"""
Multivariate regression model: Market Value ~ performance stats.

Fits a linear model of a player's market value against a set of
performance and potential-based features (age, net potential, goals,
passing accuracy, defensive actions, etc.). Optionally prints a full
statsmodels OLS summary with p-values and R-squared, matching the
"Detailed Analysis" section of docs/EPQ_Essay.pdf.

Usage:
    python src/multivariate_model.py --position attackers
    python src/multivariate_model.py --position midfielders --ols
"""

import argparse
from pathlib import Path

import pandas as pd
import statsmodels.formula.api as smf
from sklearn.linear_model import LinearRegression

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
POSITIONS = {
    "attackers": DATA_DIR / "attackers.csv",
    "midfielders": DATA_DIR / "midfielders.csv",
    "defenders": DATA_DIR / "defenders.csv",
}

FEATURES = [
    "Age", "NetPotential", "90s", "Gls", "SoTPct", "ShPer", "GPerSh", "Dist",
    "Cmp", "CmpPct", "TotDist", "Ast", "xA", "KP", "CrsPA", "TklW", "TklPct",
    "Blocks", "Int", "Clr",
]
TARGET = "Values"

# A trimmed formula used for the statsmodels OLS summary, matching the
# subset of variables discussed in the essay's Detailed Analysis section.
OLS_FORMULA = "Values ~ NetPotential + Gls + GPerSh + Dist + Cmp + TotDist"


def load_position(position: str) -> pd.DataFrame:
    df = pd.read_csv(POSITIONS[position], encoding="utf-8-sig")
    return df.fillna(0)


def fit_sklearn(df: pd.DataFrame) -> LinearRegression:
    regr = LinearRegression()
    regr.fit(df[FEATURES], df[TARGET])
    for name, coef in zip(FEATURES, regr.coef_):
        print(f"  {name:>10}: {coef:+.4f}")
    return regr


def fit_ols_summary(df: pd.DataFrame) -> None:
    model = smf.ols(OLS_FORMULA, data=df)
    results = model.fit()
    print(results.summary())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--position", choices=sorted(POSITIONS), default="attackers")
    parser.add_argument(
        "--ols",
        action="store_true",
        help="Also print a statsmodels OLS summary (coefficients, p-values, R-squared)",
    )
    args = parser.parse_args()

    df = load_position(args.position)
    print(f"Fitted coefficients for {args.position} (scikit-learn, all {len(FEATURES)} features):")
    fit_sklearn(df)

    if args.ols:
        print(f"\nOLS summary for {args.position} ({OLS_FORMULA}):\n")
        fit_ols_summary(df)


if __name__ == "__main__":
    main()
