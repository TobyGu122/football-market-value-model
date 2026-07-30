"""
Scatter-plot explorer: Net Potential vs Market Value.

Net Potential (EA FC potential rating minus current overall rating) is used
instead of raw potential to reduce multicollinearity with a player's current
ability -- see the "Preliminary Analysis" section of the accompanying essay
(docs/EPQ_Essay.pdf) for the reasoning.

Usage:
    python src/scatter_explorer.py --position midfielders
    python src/scatter_explorer.py --position attackers --save out.png
"""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
POSITIONS = {
    "attackers": DATA_DIR / "attackers.csv",
    "midfielders": DATA_DIR / "midfielders.csv",
    "defenders": DATA_DIR / "defenders.csv",
}


def load_position(position: str) -> pd.DataFrame:
    path = POSITIONS[position]
    df = pd.read_csv(path, encoding="utf-8-sig")
    return df.fillna(0)


def plot(position: str, save_path: str | None = None) -> None:
    df = load_position(position)
    x = df["NetPotential"]
    y = df["Values"]

    plt.rcParams.update({"figure.figsize": (10, 8), "figure.dpi": 100})
    fig, ax = plt.subplots()
    scatter = ax.scatter(x, y, c=y, cmap="Spectral")
    fig.colorbar(scatter, ax=ax, label="Market Value (EUR millions)")
    ax.set_title(f"Market Value vs Net Potential ({position.capitalize()})")
    ax.set_xlabel("Net Potential")
    ax.set_ylabel("Market Value (EUR millions)")

    if save_path:
        fig.savefig(save_path, bbox_inches="tight")
        print(f"Saved plot to {save_path}")
    else:
        plt.show()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--position",
        choices=sorted(POSITIONS),
        default="midfielders",
        help="Which position group to plot (default: midfielders)",
    )
    parser.add_argument(
        "--save",
        metavar="PATH",
        help="Save the figure to PATH instead of opening an interactive window",
    )
    args = parser.parse_args()
    plot(args.position, args.save)


if __name__ == "__main__":
    main()
