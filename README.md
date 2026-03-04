📈 Nifty 50 Investment Analytics Dashboard
Overview

The Nifty 50 Investment Analytics Dashboard is an interactive financial analysis web application built using Streamlit.
It provides real-time insights into the NIFTY 50 index, enabling users to analyze short-term trends, recent market performance, and comparative stock strength.

This project demonstrates practical implementation of financial data analysis, data visualization, and user-focused dashboard design using Python.

Key Features
📊 3-Month Trend Visualization

Interactive Plotly-based chart

Displays recent Nifty 50 closing price movement

Dark-themed UI for professional presentation

📅 Recent Performance Analysis

Shows last 7 trading days

Includes:

Open

High

Low

Close

Volume

🏆 Top 5 Performing Stocks (3-Month Trend)

Displays high-momentum stocks

Includes trend percentage

Advisory insights for investors

📉 Bottom 5 Performing Stocks (3-Month Trend)

Highlights underperforming stocks

Includes risk analysis and recovery outlook

Helps in informed decision-making

Technology Stack

Python

Streamlit – Web application framework

Pandas – Data manipulation

Plotly – Interactive visualizations

yFinance – Financial market data extraction

NumPy & Scikit-Learn – Analytical foundation (future predictive expansion)

Project Architecture

The application follows a structured workflow:

Fetch live Nifty 50 index data from Yahoo Finance.

Clean and preprocess datetime index (timezone handling).

Filter data for 3-month analytical window.

Generate interactive visualizations.

Display structured tabular performance insights.

Provide investor-oriented interpretation.

Installation Guide
1️⃣ Clone the Repository
git clone https://github.com/yourusername/nifty50_dashboard.git
cd nifty50_dashboard
2️⃣ Install Dependencies
pip install -r requirements.txt
3️⃣ Run the Application
streamlit run app.py

The application will launch locally at:

http://localhost:8501
Use Case

This dashboard can be used for:

Academic financial analysis projects

Beginner-level quantitative finance exploration

Investment trend monitoring

Portfolio concept demonstration

Resume and internship portfolio presentation

Future Improvements

Dynamic top/bottom stock calculation

Technical indicators (RSI, MACD, Moving Averages)

Predictive modeling using regression

Portfolio optimization module

Deployment on Streamlit Cloud

Author

Mohammed Afsal V P
BCA Student | Aspiring Data & Financial Analytics Professional