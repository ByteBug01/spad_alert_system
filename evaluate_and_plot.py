# evaluate_and_plot.py
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data.csv")

plt.figure(figsize=(7,5))
colors = ['green' if r == 0 else 'red' for r in data['risk']]
plt.scatter(data['speed_kmph'], data['distance_to_signal_m'], c=colors)
plt.xlabel("Speed (km/h)")
plt.ylabel("Distance to Signal (m)")
plt.title("SPAD Risk Zones (Red = High Risk)")
plt.show()