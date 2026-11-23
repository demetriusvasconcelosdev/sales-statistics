from pathlib import Path
import sys
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
out = Path("output")
out.mkdir(exist_ok=True)
df = pd.DataFrame({"month": range(1, 13), "sales": rng.integers(800, 2000, 12)})
if len(sys.argv) > 1:
    df = pd.read_csv(sys.argv[1])
df.describe(include="all").to_csv(out / "summary.csv")
print(df.sales.mean())
plt.bar(df.month, df.sales)
plt.axhline(df.sales.mean(), color="red")
plt.plot(df.month, df.sales, color="black")
df.to_csv(out / "results.csv", index=False)
plt.savefig(out / "chart.png", bbox_inches="tight")
