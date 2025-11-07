# data_simulation.py
import pandas as pd
import numpy as np

np.random.seed(0)
n = 300  # number of samples

data = pd.DataFrame({
    'speed_kmph': np.random.randint(30, 130, n),
    'distance_to_signal_m': np.random.randint(100, 800, n),
    'brake_distance_m': np.random.randint(200, 600, n),
    'driver_alertness': np.random.randint(4, 10, n),
    'weather': np.random.randint(0, 2, n)
})

# Rule-based risk label
data['risk'] = ((data.speed_kmph > 80) & 
                (data.distance_to_signal_m < 300) | 
                (data.driver_alertness < 6)).astype(int)

# Save dataset
data.to_csv("data.csv", index=False)
print("✅ data.csv created successfully with", len(data),"rows.")