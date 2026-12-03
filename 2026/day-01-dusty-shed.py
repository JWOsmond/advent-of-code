import math

import pandas as pd


if __name__ == "__main__":
    with open("2026/input/ids.txt") as f:
        ids_lines = f.readlines()
    ids = [int(id.strip()) for id in ids_lines]
    id_df = pd.DataFrame({"id": ids})
    most_common = id_df["id"].value_counts().head(3).index
    least_common = id_df["id"].value_counts().tail(3).index
    print(f"Most common: {math.prod(most_common)}")
    print(f"Least common: {math.prod(least_common)}")
