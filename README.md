# 📊 Retail Sales Data Analyzer



# 📌 Project Overview
The Retail Sales Data Analyzer is a Python-based application
designed to load, process, analyze, and visualize retail sales data from
a CSV file. It calculates key sales metrics, supports filtering by
user-defined conditions, and generates visualizations that help identify
sales trends and patterns.

This project demonstrates core Python programming concepts, including
control structures, arrays, object-oriented programming (OOP), NumPy,
Pandas, Matplotlib, and Seaborn.
🎯 Objectives
- Build a Python tool to process and analyze retail sales data.
- Read sales records from a CSV file and validate the input.
- Demonstrate the use of control structures, arrays, and OOP.
- Clean, manipulate, and aggregate data using Pandas and NumPy.
- Calculate meaningful sales metrics.
- Present insights through clear visualizations.
# 🛠️ Features
- 📂 Loads retail sales data from a CSV file.
- ✅ Validates the file format and checks for missing or invalid
  values.
- 🧹 Cleans and processes data using Pandas.
- 📊 Calculates total sales, average sales, and the most popular
  product.
- 🔎 Filters records using conditions such as product category or date
  range.
- 🔢 Uses NumPy for numerical calculations, including sales
  percentages and growth rates.
- 📈 Generates a category-wise sales bar chart.
- 📉 Generates a sales trend line graph over time.
- 🌡️ Generates a heatmap to explore the relationship between product
  prices and quantities sold.
- 🎨 Uses Seaborn to improve visualization aesthetics.
- 📋 Displays a summary report of the analysis.

# 📂 Dataset Details
The project uses a sample CSV file named retail_sales.csv. The
dataset contains the following columns:

  Column            Description
  Date            Sales transaction date in YYYY-MM-DD format
Product         Name of the product sold
Category        Product category
Price           Price per unit
Quantity Sold   Number of units sold
Total Sales     Total sales amount for the record

The sample dataset may be generated for project testing. Ensure that the
CSV file uses the column names and data formats listed above.
# 🧠 Concepts Used
✅ Control Structures & Arrays
- Use if-else statements to validate file structure and identify
  missing or invalid entries.
- Use loops to iterate through records and apply conditional checks.
- Use arrays where appropriate for storing or processing numerical
  values.
✅ Object-Oriented Programming (OOP)
The application is organized around a RetailAnalyzer class, which
encapsulates the main analysis operations.

The class includes the following methods:
- load_data(self, file_path) -- Reads the dataset using Pandas.
- calculate_metrics(self) -- Calculates total sales, average sales,
  and the most popular product.
- filter_data(self, condition) -- Filters records using user-defined
  criteria, such as category or date range.
- display_summary(self) -- Displays a summary report of the
  analysis.
✅ NumPy
- Performs numerical operations on sales data.
- Supports calculations such as average values, sales percentages, and
  growth rates.
✅ Pandas
- Loads and cleans the CSV dataset.
- Handles missing values.
- Aggregates sales by product, category, and date.
- Creates additional columns for computed metrics.
- Filters and manipulates records efficiently.
✅ Matplotlib & Seaborn
- Bar Chart: Displays total sales by product category.
- Line Graph: Shows sales trends over time.
- Heatmap: Shows the relationship or correlation between product
  prices and quantities sold.
- Uses Seaborn to enhance the appearance of charts.
- Includes suitable titles, axis labels, and legends where applicable.
🧾 Program Structure
Retail_Sales_Data_Analyzer/
│
├── retail_analyzer.py   # Main Python application
├── retail_sales.csv     # Sample retail sales dataset
└── README.md            # Project documentation
# ⚙️ Requirements
- Python 3.x
- NumPy
- Pandas
- Matplotlib
- Seaborn
Install the required libraries using:
pip install numpy pandas matplotlib seaborn
▶️ How to Run the Program
1. Install Python 3.x on your system.
2. Place retail_analyzer.py and retail_sales.csv in the project
   folder.
3. Install the required libraries using the command shown above.
4. Open a terminal or command prompt.
5. Navigate to the project folder.
6. Run the application:
python retail_analyzer.py
7. When prompted, provide the path to the retail sales CSV file (for
   example, retail_sales.csv).
8. Follow the prompts to view the analysis, apply filters, and generate
   visualizations.
# 🔄 Example Workflow
1. Input Validation
   - Prompt the user to provide the retail_sales.csv file.
   - Validate the file format and required columns.
   - Check the dataset for missing or invalid values.
2. Data Loading
   - Load the CSV file using the load_data() method.
3. Analysis and Metrics
   - Use calculate_metrics() to calculate total sales, average
     sales, and the most popular product.
4. Data Filtering
   - Use filter_data() to filter sales records by product category
     or date range.
5. Data Visualization
   - Generate a bar chart of total sales by product category.
   - Generate a line graph showing sales trends over time.
   - Generate a heatmap showing the relationship between product
     prices and quantities sold.
6. Summary
   - Use display_summary() to present the analysis results in a
     readable summary report.

# 🧪 Testing Notes
- Test the application with the supplied sample dataset.
- Also test edge cases, including missing values, invalid entries, an
  incorrect file format, and an empty dataset.
- Check that filtering works for different categories and date ranges.
- Verify that charts include clear titles and labels.
# 📦 Submission Requirements
Submit the following project files:
- retail_analyzer.py -- The Python source code.
- retail_sales.csv -- The sample dataset used for testing.
- README.md -- Setup instructions and project explanation.
# 🚀 Future Enhancements
- Add more advanced sales metrics and comparisons.
- Support additional filtering options.
- Export analysis summaries and charts to files.
- Add an interactive dashboard or graphical user interface.


📄 License
python developer Apeksha

| ✨ Happy Coding! ✨ |
