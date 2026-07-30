# Modelling Footballers' Market Value from Potential & Performance Data

**Research question:** *How far can we model the relationship between footballers' potential and their market values using numerical data?*

This project was originally completed as an AQA Level 3 Extended Project Qualification (EPQ) and has been cleaned up here as a standalone data analysis project. It investigates whether a player's transfer market value can be predicted from purely numerical data: on-pitch performance stats and a video-game-derived "potential" rating, inspired by the sabermetrics approach popularised in *Moneyball*.

## Summary

- **Data sources:** on-pitch performance stats for the 2022/23 Premier League season from [FBref](https://fbref.com), player potential ratings from the EA Sports FC 24 player dataset, and market valuations from Transfermarkt (both via public Kaggle datasets).
- **Sample:** 478 outfield players (goalkeepers excluded), split into attackers, midfielders, and defenders and analysed separately, since the factors that drive value differ by position.
- **Key engineered feature — Net Potential:** `Potential - Overall Rating`. Raw potential turned out to be highly correlated with a player's current stats (multicollinearity), so this project uses the *gap* between potential and current ability as a cleaner signal of unrealised upside.
- **Methods:** exploratory scatter plots, simple linear regression (market value vs. potential), and multivariate linear regression / OLS (market value vs. a set of performance features), with statistical significance assessed via p-values and adjusted R-squared.
- **Headline finding:** Net Potential has a statistically significant positive relationship with market value for attackers and defenders (p < 0.05), but not for midfielders (p ≈ 0.28) — likely because the midfield role is too tactically varied to be captured well by a fixed stat sheet. Adjusted R-squared across positions sits around 0.5, meaning numerical stats alone explain roughly half of the variation in market value, with real-world context (reputation, media hype, non-numeric scouting judgement, etc.) accounting for the rest.

The full write-up, including literature review, methodology, and a critical discussion of the model's limitations, is in [`docs/EPQ_Essay.pdf`](docs/EPQ_Essay.pdf).

## Example output

| Net Potential vs. Market Value (Midfielders) | Potential vs. Market Value, fitted line (Attackers) |
| --- | --- |
| ![Scatter plot of net potential vs market value for midfielders](assets/scatter_midfielders.png) | ![Regression line of potential vs market value for attackers](assets/regression_attackers.png) |

## Repository structure

```
.
├── data/                   # Cleaned FBref + potential + market value data, split by position
│   ├── attackers.csv
│   ├── midfielders.csv
│   ├── defenders.csv
│   └── all_players.csv
├── src/
│   ├── scatter_explorer.py     # Colour-coded scatter plot: Net Potential vs. Market Value
│   ├── simple_regression.py    # Single-variable regression: Potential vs. Market Value
│   └── multivariate_model.py   # Multivariate regression across performance features
├── docs/
│   └── EPQ_Essay.pdf       # Full written analysis and discussion
├── assets/                 # Sample output images used in this README
└── requirements.txt
```

## Getting started

```bash
git clone https://github.com/<your-username>/football-market-value-model.git
cd football-market-value-model
pip install -r requirements.txt
```

Run any of the analyses, choosing a position with `--position` (`attackers`, `midfielders`, or `defenders`):

```bash
# Colour-coded scatter of Net Potential vs. Market Value
python src/scatter_explorer.py --position midfielders

# Simple linear regression of Potential vs. Market Value, with fitted line
python src/simple_regression.py --position attackers

# Multivariate regression across 20 performance features, with an optional
# full statsmodels OLS summary (coefficients, p-values, R-squared)
python src/multivariate_model.py --position defenders --ols
```

Each script also accepts `--save <path>` to export the figure instead of opening an interactive window.

## Data columns

Each position CSV contains one row per player with columns for age, minutes played (`90s`), shooting (`Gls`, `Sh`, `SoT`, `xG`, ...), passing (`Cmp`, `CmpPct`, `TotDist`, `Ast`, `xA`, `KP`, ...), and defending (`Tkl`, `TklW`, `Blocks`, `Int`, `Clr`, ...), alongside `Potential`, `Overalls`, `NetPotential`, and the target variable `Values` (market value, in EUR millions).

## Limitations

As discussed in the full essay, a model built purely on numerical stats cannot capture qualitative factors — leadership, tactical context, media profile, injury history — that also drive market value. Adjusted R-squared around 0.5 reflects that ceiling. See `docs/EPQ_Essay.pdf` for a full discussion of limitations and suggested improvements (incorporating scouting reports, video analysis, and bias-aware feature selection).

## License

MIT — see [LICENSE](LICENSE).
