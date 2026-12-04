# Executive BI Dashboard

## Project Overview
This project is an interactive Business Intelligence Dashboard built using Python, Streamlit, and Plotly.

The dashboard analyzes online retail sales data to help understand business performance and sales trends.

## Dataset
The project uses the Online Retail dataset, which contains sales transactions from an online retail store.

## Data Cleaning
Data cleaning was performed using Pandas in a separate Python file (`cleaning.py`).

The cleaning steps include:
- Removing duplicate records.
- Removing rows with missing product descriptions.
- Removing invalid quantities and prices.
- Calculating total revenue for each transaction.

## Dashboard Features
The dashboard includes:

- Interactive filters by country, date, and product.
- Key Performance Indicators (KPIs).
- Monthly Sales Trend.
- Sales by Country.
- Product Performance Analysis.
- Automated Business Insights.
- Download filtered data as a CSV file.

## Technologies Used
- Python
- Pandas
- Streamlit
- Plotly
- Excel

## Project Structure
- `app.py`: Main dashboard application.
- `cleaning.py`: Data cleaning process.
- `data/`: Original and cleaned datasets.
- `requirements.txt`: Required Python libraries.
- `.streamlit/`: Dashboard theme settings.

## How to Run the Project
1. Clone the repository.
2. Install the required libraries:
   `pip install -r requirements.txt`
3. Run the dashboard:
   `streamlit run app.py`

## Project Goal
The main goal of this project is to practice data cleaning, data analysis, and building interactive dashboards to support business decisions.

## Business Recommendations

1. **Focus on the UK Market:** The United Kingdom generates the highest revenue. The business should maintain its strong presence in this market and explore opportunities to increase sales.

2. **Improve Product Performance:** DOTCOM POSTAGE is the top product by revenue. The business should analyze its sales performance and customer demand to identify opportunities for improvement in other products.

3. **Prepare for Peak Sales Periods:** November 2011 recorded the highest monthly revenue. The business should prepare inventory and marketing campaigns before expected peak sales periods.
