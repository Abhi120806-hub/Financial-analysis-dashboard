# Financial Sector Analysis 

A full-stack algorithmic trading dashboard built with Python and Flask. This system fetches historical stock market data, computes moving average crossovers (20-day/50-day), and visualizes momentum shifts to identify "Buy-in-Dip" regimes.

## Features
* **Live Data Ingestion:** Utilizes `yfinance` to pull NSE market data on demand.
* **Pattern Recognition:** Custom Pandas logic to detect short-term vs long-term trend crossovers.
* **Visual Storytelling:** Generates interactive Matplotlib charts injected dynamically into a clean HTML/CSS frontend.

## Tech Stack
* **Backend:** Python, Flask
* **Data Processing:** Pandas, NumPy
* **Visualization:** Matplotlib
* **Frontend:** HTML5, CSS3, Jinja2

## Dashboard Preview
<img width="1347" height="746" alt="Screenshot 2026-05-31 011202" src="https://github.com/user-attachments/assets/2756e796-7877-4ca3-8318-6574f74d5a13" />

## How to Run Locally
1. Clone the repository: `git clone https://github.com/[YourUsername]/[RepoName].git`
2. Install dependencies: `pip install flask yfinance pandas matplotlib`
3. Run the server: `python app.py`
4. Open `http://127.0.0.1:5000` in your browser.
