"""Six well-known datasets, one chart each, showing what a first look gets wrong."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SEABORN = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/{}.csv"
WINE = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv"
TEAL, ORANGE, BLUE, GREY = "#0e7490", "#d9682b", "#2f6fbd", "#94a3b8"
CHARTS = Path("charts")


def load(name):
    return pd.read_csv(WINE, sep=";") if name == "wine" else pd.read_csv(SEABORN.format(name))


def slope(x, y):
    return np.polyfit(x, y, 1)


def titanic(ax):
    df = load("titanic")
    rate = df.pivot_table(index="pclass", columns="sex", values="survived") * 100
    rate[["female", "male"]].plot.bar(ax=ax, color=[TEAL, ORANGE], rot=0)
    for bars in ax.containers:
        ax.bar_label(bars, fmt="%.0f%%")
    ax.set(xlabel="Ticket class", ylabel="Survived (%)", ylim=(0, 109))
    ax.legend(["Women", "Men"])
    print(rate.round(1), "\nfirst-class men against third-class women:", rate.loc[1, "male"].round(1), rate.loc[3, "female"].round(1))


def cars(ax):
    df = load("mpg")
    for origin, colour in (("usa", ORANGE), ("europe", BLUE), ("japan", TEAL)):
        part = df[df["origin"] == origin]
        ax.scatter(part["weight"], part["mpg"], s=14, color=colour, alpha=0.6, label={"usa": "USA"}.get(origin, origin.title()))
    a, b = slope(df["weight"], df["mpg"])
    ax.plot(df["weight"].agg(["min", "max"]), a * df["weight"].agg(["min", "max"]) + b, color="black", linewidth=1)
    ax.set(xlabel="Weight (lb)", ylabel="Miles per gallon")
    ax.legend()
    df["left_over"] = df["mpg"] - (a * df["weight"] + b)
    print("mpg by origin", df.groupby("origin")["mpg"].mean().round(1).to_dict(),
          "\nafter weight", df.groupby("origin")["left_over"].mean().round(1).to_dict(),
          "\ncorrelation with weight", round(df["mpg"].corr(df["weight"]), 2))


def diamonds(ax):
    df = load("diamonds")
    order = ["Fair", "Good", "Very Good", "Premium", "Ideal"]
    near_one = df[df["carat"].between(0.95, 1.05)]
    table = pd.DataFrame({"All sizes": df.groupby("cut")["price"].median(),
                          "Only about 1 carat": near_one.groupby("cut")["price"].median()}).loc[order]
    table.plot.bar(ax=ax, color=[GREY, TEAL], rot=0)
    ax.set(xlabel="Cut, worst to best", ylabel="Median price ($)")
    print(table, "\nmedian carat", df.groupby("cut")["carat"].median().loc[order].to_dict(), len(near_one))


def penguins(ax):
    df = load("penguins").dropna(subset=["bill_depth_mm", "body_mass_g"])
    x, y = "bill_depth_mm", "body_mass_g"
    for (species, part), colour in zip(df.groupby("species"), (ORANGE, BLUE, TEAL)):
        ax.scatter(part[x], part[y], s=14, color=colour, alpha=0.5, label=species)
        ends = part[x].agg(["min", "max"])
        ax.plot(ends, np.polyval(slope(part[x], part[y]), ends), color=colour, linewidth=2)
        print(species, "correlation", round(part[x].corr(part[y]), 2))
    ends = df[x].agg(["min", "max"])
    ax.plot(ends, np.polyval(slope(df[x], df[y]), ends), color="black", linestyle="--", label="All together")
    ax.set(xlabel="Bill depth (mm)", ylabel="Body mass (g)")
    ax.legend(fontsize=8)
    print("all together", round(df[x].corr(df[y]), 2))


def wine(ax):
    full = load("wine")
    df = full.drop_duplicates()
    corr = df.corr()["quality"].drop("quality").sort_values()
    ax.barh([c.capitalize().replace("Ph", "pH") for c in corr.index], corr, color=np.where(corr > 0, TEAL, ORANGE))
    ax.set(xlabel="Correlation with the tasters' score")
    ax.axvline(0, color="black", linewidth=0.8)
    print(len(full), "rows,", len(df), "different;", f"{df['quality'].isin([5, 6]).mean():.1%} score 5 or 6\n", corr.round(2).to_dict())


def tips(ax):
    df = load("tips")
    percent = 100 * df["tip"] / df["total_bill"]
    ax.scatter(df["total_bill"], percent, s=16, color=TEAL, alpha=0.6)
    ax.axhline(percent.median(), color=ORANGE, label=f"Median {percent.median():.1f}%")
    ax.set(xlabel="Bill ($)", ylabel="Tip (% of the bill)", ylim=(0, 45))
    ax.legend()
    print("tip against bill", round(df["tip"].corr(df["total_bill"]), 2), "percent against bill", round(percent.corr(df["total_bill"]), 2),
          "\nby day", percent.groupby(df["day"]).mean().round(1).to_dict(), df["day"].value_counts().to_dict(),
          "\nwithin 10 to 20%:", f"{percent.between(10, 20).mean():.0%}", "hidden above 45%:", int((percent > 45).sum()))


STUDIES = {
    titanic: "Titanic: sex mattered more than class", cars: "Cars: weight explains most of the fuel gap",
    diamonds: "Diamonds: worse cuts look dearer until size is equal", penguins: "Penguins: the overall trend points the wrong way",
    wine: "Red wine: alcohol goes with better scores", tips: "Tips: bigger bills get smaller percentages",
}

if __name__ == "__main__":
    CHARTS.mkdir(exist_ok=True)
    plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})
    for study, title in STUDIES.items():
        print(f"\n== {study.__name__}")
        fig, ax = plt.subplots(figsize=(7, 4.3))
        study(ax)
        ax.set_title(title, loc="left", fontweight="bold")
        fig.tight_layout()
        fig.savefig(CHARTS / f"{study.__name__}.png", dpi=140)
        plt.close(fig)
