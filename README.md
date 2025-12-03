# Sales Analysis Project

This project analyzes sales data to identify the most popular products per zip code and the top-performing stores.

## Files Included
- `finance_liquor_sales.csv` – Excel dataset containing sales information
- `python_assignment.py` – Python script used for data analysis and visualization
- `matplot_scatter.png`, `seaborn_bar.png` – Images generated from the analysis (scatter plot, bar chart)

## Project Description
The goal of this project is to analyze sales data from 2016 to 2019 and visualize key insights using Python libraries such as Matplotlib and Seaborn.

## Analysis Steps

1. Used Visual Studio Code for Python to read the CSV file and test the program.  
2. Selected data from 2016–2019 and identified the most popular products by zip code.  
3. Used the Matplotlib library to create a scatter plot using the fields `zip_code`, `bottles_sold`, and `item_number`.  
4. Added colors to the plot for better visualization.  
5. Calculated the sales percentage and selected the top 15 stores in ascending order.  
6. Used the Seaborn library to create a bar chart showing the sales percentage and the store names.

## How to Run
1. Make sure Python 3.x is installed.  
2. Install required libraries:
   ```bash
   pip install pandas matplotlib seaborn

