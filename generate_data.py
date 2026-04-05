import pandas as pd
import numpy as np

np.random.seed(42)

data = {
    "heart_rate": np.random.randint(60, 140, 500),
    "spo2": np.random.randint(80, 100, 500),
    "resp_rate": np.random.randint(12, 35, 500),
    "temperature": np.random.uniform(36, 40, 500),
    "bp": np.random.randint(80, 180, 500)
}

df = pd.DataFrame(data)

df["risk"] = (
    (df["heart_rate"] > 120) |
    (df["spo2"] < 90) |
    (df["resp_rate"] > 25) |
    (df["temperature"] > 38.5)
).astype(int)

df.to_csv("data/icu_data.csv", index=False)

print("✅ Dataset ready!")