import numpy as np
import pandas as pd
from .domain import validate


def analyze(df, *, out, plt):
    validate(df)
    out.mkdir(exist_ok=True, parents=True)
    df.describe(include="all").to_csv(out / "summary.csv")

    print(df.sales.mean())
    plt.bar(df.month, df.sales)
    plt.axhline(df.sales.mean(), color="red")
    plt.plot(df.month, df.sales, color="black")
    df.to_csv(out / "results.csv", index=False)
    plt.savefig(out / "chart.png", bbox_inches="tight")

    plt.close("all")
