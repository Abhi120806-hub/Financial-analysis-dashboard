import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
print("Fetching data for Suzlon Energy...")

# 1. Download the historical data (SUZLON.NS is the ticker on NSE)
ticker = "SUZLON.NS"
# Pulling data from the last couple of years up to today
suzlon_data = yf.download(ticker, start="2024-01-01", end="2026-05-30")

# 2. Apply PANDAS: Calculate Moving Averages for pattern recognition
# A 20-day moving average smooths out the daily static to show the real trend
suzlon_data['20_MA'] = suzlon_data['Close'].rolling(window=20).mean()
suzlon_data['50_MA'] = suzlon_data['Close'].rolling(window=50).mean()

# 3. Clean the data (Drop the rows at the beginning that don't have enough days for the MA)
suzlon_data = suzlon_data.dropna()

# 4. Prove it works: Print the last 5 days of data
print("\n--- Latest Market Data ---")
print(suzlon_data[['Close', '20_MA', '50_MA']].tail())

print("\nData pipeline ready for AI integration!")

# --- PATTERN RECOGNITION LOGIC ---
print("Applying Pattern Recognition Logic...")

# 1. Default state is 0 (Avoid / No Action)
suzlon_data['Signal'] = 0.0

# 2. Define the State: When 20_MA > 50_MA, short-term momentum is beating long-term trend
suzlon_data.loc[suzlon_data['20_MA'] > suzlon_data['50_MA'], 'Signal'] = 1.0

# 3. Detect the exact moment the state changes using Pandas .diff()
# This subtracts yesterday's Signal from today's Signal.
# If yesterday was 0 and today is 1, the difference is 1.0 (BUY TRIGGER)
# If yesterday was 1 and today is 0, the difference is -1.0 (SELL TRIGGER)
suzlon_data['Position'] = suzlon_data['Signal'].diff()


# --- VISUAL STORYTELLING (Matplotlib) ---
print("Generating system visualization...")
plt.figure(figsize=(14, 7))

# Plot the raw closing price and our smoothed MA features
plt.plot(suzlon_data.index, suzlon_data['Close'], label='Suzlon Close Price', color='grey', alpha=0.5)
plt.plot(suzlon_data.index, suzlon_data['20_MA'], label='20-Day MA (Fast)', color='blue', alpha=0.8)
plt.plot(suzlon_data.index, suzlon_data['50_MA'], label='50-Day MA (Slow)', color='orange', alpha=0.8)

# Plot the BUY signals (Green Up-Arrows) exactly where Position == 1.0
buy_signals = suzlon_data[suzlon_data['Position'] == 1.0]
plt.plot(buy_signals.index, buy_signals['20_MA'], '^', markersize=12, color='green', lw=0, label='BUY Signal')

# Plot the SELL signals (Red Down-Arrows) exactly where Position == -1.0
sell_signals = suzlon_data[suzlon_data['Position'] == -1.0]
plt.plot(sell_signals.index, sell_signals['20_MA'], 'v', markersize=12, color='red', lw=0, label='SELL Signal')

# Format the chart beautifully
plt.title('Suzlon Pattern Engine: Automated Crossover Detection')
plt.ylabel('Price (INR)')
plt.xlabel('Date')
plt.legend(loc='best')
plt.grid(True, alpha=0.3)

# Render the interface
plt.show()