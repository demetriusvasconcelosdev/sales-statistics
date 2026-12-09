import numpy as np
import pandas as pd


def load(paths):
    rng = np.random.default_rng(42)

    df = pd.DataFrame({"month": range(1, 13), "sales": rng.integers(800, 2000, 12)})
    if paths:
        df = pd.read_csv(paths[0])

    return (df,)
