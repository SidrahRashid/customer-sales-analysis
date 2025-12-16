# Customer Sales Analysis – Project

## 📌 Project Overview
This project demonstrates **advanced data manipulation using Pandas** to analyze
customer sales data. The objective is to understand purchasing patterns, analyze
sales performance, and generate meaningful business insights using real-world data.

The project includes **data cleaning, aggregation, filtering, pivot tables,
merging datasets, and professional visualizations**, forming a complete
data analysis pipeline.

---

## 🎯 Project Objectives
- Analyze sales performance across products and regions
- Identify overall revenue trends and patterns
- Apply advanced Pandas operations (grouping, filtering, pivot tables)
- Merge sales data with customer churn data where possible
- Create multiple professional visualizations
- Generate actionable insights from data

---

## 🛠️ Technologies Used
- **Python**
- **Pandas** (data manipulation and analysis)
- **Matplotlib** (data visualization)

---

## 📂 Project Structure
- customer-sales-analysis/
│
├── customer_analysis.py
├── sales_data.csv
├── customer_churn.csv
├── analysis_report.txt
├── requirements.txt
│
└── visualizations/
├── sales_by_region.png
├── monthly_sales_trend.png
└── pivot_sales_by_region.png


---

## ⚙️ Setup and Installation Instructions

### Prerequisites
- Python 3.x installed on your system

### Steps to Run the Project
1. Clone or download the repository
2. Navigate to the project directory
3. Install required libraries:
pip install -r requirements.txt
4. Run the analysis script:
python customer_analysis.py


---

## 🧠 Code Structure Explanation

### `customer_analysis.py`
- Loads sales and customer datasets
- Normalizes column names to avoid case-sensitivity issues
- Converts date columns and extracts year/month
- Performs data cleaning and duplicate removal
- Applies advanced aggregations and filtering
- Creates pivot tables for multi-dimensional analysis
- Generates professional charts and saves them automatically
- Handles empty merges and errors gracefully

### `sales_data.csv`
- Contains transactional sales data including:
- Date
- Product
- Quantity
- Price
- Customer ID
- Region
- Total Sales

### `customer_churn.csv`
- Contains customer-level attributes such as:
- Customer tenure
- Payment method
- Contract type
- Senior citizen flag
- Churn indicator

---

## 📊 Visualizations Included
- **Bar Chart:** Sales by Region  
- **Line Chart:** Monthly Sales Trend  
- **Pivot-Based Stacked Bar Chart:** Product-wise Sales Distribution by Region  

All charts are saved in the `visualizations/` folder.

---

## 📈 Key Analysis Techniques Used
- Grouping and aggregation (`groupby`)
- Multi-condition filtering (AND conditions)
- String operations on text columns
- Datetime extraction (year, month)
- Dataset merging with validation
- Pivot table creation for summarization
- Error handling for real-world data issues

---

## 🧪 Technical Requirements Fulfilled
✔ Pandas used for all data manipulation  
✔ More than 3 aggregations performed  
✔ Dataset merging implemented with validation  
✔ Pivot table created and visualized  
✔ Multiple chart types used  
✔ Professional formatting and documentation  
✔ Error handling and robustness  

---

## 🔍 Key Insights
- Certain regions contribute significantly more to total revenue
- Product performance varies across regions
- Monthly trends indicate seasonality in sales
- Pivot-based visualization enables multi-dimensional comparison

---

## 📌 Conclusion
This project successfully demonstrates **advanced data analysis techniques**
using Pandas and Matplotlib. It reflects real-world data challenges such as
inconsistent keys and empty merges, handled using professional and robust
approaches.

---

## 📄 Author
**Sidrah Rashid**  
Advanced Data Manipulation with Pandas
