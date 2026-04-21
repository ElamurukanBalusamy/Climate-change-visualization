import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Sample dataset (Global temperature anomaly in °C)
data = {
    "Year": list(range(2000, 2021)),
    "Temperature_Anomaly": [
        0.42, 0.44, 0.48, 0.51, 0.54,
        0.62, 0.64, 0.66, 0.54, 0.64,
        0.70, 0.58, 0.63, 0.67, 0.74,
        0.87, 0.99, 0.91, 0.85, 0.98, 1.02
    ]
}

df = pd.DataFrame(data)

# Set style
sns.set()

# Plot
plt.figure()
plt.plot(df["Year"], df["Temperature_Anomaly"], marker='o')

# Labels and title
plt.title("Global Temperature Anomaly (2000–2020)")
plt.xlabel("Year")
plt.ylabel("Temperature Anomaly (°C)")

# Show grid
plt.grid()

# Display plot
plt.show()
