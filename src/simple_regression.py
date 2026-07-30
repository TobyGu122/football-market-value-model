"""
Simple linear regression: Potential vs Market Value.

Fits a single-variable OLS line (Market Value ~ Potential) and plots the
data with the fitted regression line overlaid. This is the preliminary,
single-factor analysis described before the multivariate model in
docs/EPQ_Essay.pdf.

Usage:
    python src/simple_regression.py --position attackers
"""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats
from sklearn.linear_model import LinearRegression

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
POSITIONS = {
    "attackers": DATA_DIR / "attackers.csv",
    "midfielders": DATA_DIR / "midfielders.csv",
    "defenders": DATA_DIR / "defenders.csv",
}


def load_position(position: str) -> pd.DataFrame:
    df = pd.read_csv(POSITIONS[position], encoding="utf-8-sig")
    return df.fillna(0)


def fit_and_plot(position: str, save_path: str | None = None) -> None:
    df = load_position(position)
    x = df["Potential"]
    y = df["Values"]

    # scikit-learn expects a 2D feature matrix, hence the double brackets.
    regr = LinearRegression()
    regr.fit(x.to_frame(), y)
    print(f"scikit-learn slope: {regr.coef_[0]:.4f}")

    slope, intercept, r, p, std_err = stats.linregress(x, y)
    print(f"scipy linregress -> slope={slope:.4f}, r={r:.4f}, p={p:.4g}")

    fitted_line = slope * x + intercept

    fig, ax = plt.subplots()
    ax.scatter(x, y, label="Players")
    ax.plot(x.sort_values(), (slope * x.sort_values() + intercept), color="red", label="Fitted line")
    ax.set_title(f"Market Value vs Potential ({position.capitalize()})")
    ax.set_xlabel("Potential")
    ax.set_ylabel("Market Value (EUR millions)")
    ax.legend()

    if save_path:
        fig.savefig(save_path, bbox_inches="tight")
        print(f"Saved plot to {save_path}")
    else:
        plt.show()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--position", choices=sorted(POSITIONS), default="attackers")
    parser.add_argument("--save", metavar="PATH", help="Save the figure instead of showing it")
    args = parser.parse_args()
    fit_and_plot(args.position, args.save)


if __name__ == "__main__":
    main()
