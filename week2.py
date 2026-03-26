import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Generate dates for one year (leap year 2024 with 366 days)
dates = pd.date_range(start="2024-01-01", end="2024-12-30")

# Generate realistic stock price data
np.random.seed(42)  # For reproducibility
base_price = 100
price_changes = np.random.normal(
    loc=0, scale=1, size=len(dates))  # Daily random changes
# Cumulative sum for realistic stock prices
stock_prices_realistic = np.cumsum(price_changes) + base_price

# Generate realistic volatility data for the heatmap (12 months x 31 days)
volatility_realistic = np.abs(
    np.random.normal(loc=0.5, scale=0.2, size=(12, 31)))

# Plot the line chart and heatmap together
fig, axes = plt.subplots(2, 1, figsize=(10, 10))

# Line chart for stock prices
axes[0].plot(dates, stock_prices_realistic, label="Stock Price", color="green")
axes[0].set_title("Realistic Stock Prices Over Time")
axes[0].set_xlabel("Date")
axes[0].set_ylabel("Price ($)")
axes[0].grid(True, linestyle='--', alpha=0.6)
axes[0].legend()

# Heatmap for volatility
im = axes[1].imshow(volatility_realistic, aspect="auto",
                    cmap="coolwarm", interpolation="nearest")
axes[1].set_title("Daily Volatility Heatmap")
axes[1].set_xlabel("Day of Month")
axes[1].set_ylabel("Month")
fig.colorbar(im, ax=axes[1], orientation="vertical", label="Volatility Level")

# Adjust layout and show the plot
plt.tight_layout()
plt.show()
