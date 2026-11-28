

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class RetailAnalyzer:

    
    REQUIRED_COLUMNS = [
        "Date",
        "Product",
        "Category",
        "Price",
        "Quantity Sold",
        "Total Sales",
    ]

    def __init__(self):
        self.data = None

    def load_data(self, file_path):
        
        if not os.path.exists(file_path):
            print("Error: The file was not found. Check the file path and try again.")
            return False

        if not file_path.lower().endswith(".csv"):
            print("Error: Please provide a CSV file.")
            return False

        try:
            data = pd.read_csv(file_path)
        except Exception as error:
            print("Could not read the CSV file:", error)
            return False

        
        missing_columns = []
        for column in self.REQUIRED_COLUMNS:
            if column not in data.columns:
                missing_columns.append(column)

        if len(missing_columns) > 0:
            print("Error: The CSV is missing these columns:", missing_columns)
            return False

        if data.empty:
            print("Error: The CSV file has no records.")
            return False

        original_count = len(data)

        
        data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
        numeric_columns = ["Price", "Quantity Sold", "Total Sales"]
        for column in numeric_columns:
            data[column] = pd.to_numeric(data[column], errors="coerce")

        
        data = data.dropna(subset=["Date", "Product", "Category"])

        
        for column in numeric_columns:
            if data[column].isna().any():
                median_value = data[column].median()
                if pd.isna(median_value):
                    median_value = 0
                data[column] = data[column].fillna(median_value)

        
        data = data[(data["Price"] >= 0) & (data["Quantity Sold"] >= 0)]

        
        data["Total Sales"] = data["Price"] * data["Quantity Sold"]

        if data.empty:
            print("Error: No valid records remain after cleaning the dataset.")
            return False

        data["Quantity Sold"] = data["Quantity Sold"].astype(int)
        data = data.sort_values("Date").reset_index(drop=True)
        self.data = data

        removed_count = original_count - len(data)
        print("\nDataset loaded successfully!")
        print("Rows read:", original_count)
        print("Rows removed during cleaning:", removed_count)
        print("Valid rows available for analysis:", len(data))
        return True

    def calculate_metrics(self):
        
        if self.data is None or self.data.empty:
            print("Please load a dataset first.")
            return None

        total_sales = np.sum(self.data["Total Sales"].to_numpy())
        average_sales = np.mean(self.data["Total Sales"].to_numpy())

        product_quantities = self.data.groupby("Product")["Quantity Sold"].sum()
        most_popular_product = product_quantities.idxmax()
        most_popular_quantity = product_quantities.max()

        metrics = {
            "total_sales": total_sales,
            "average_sales": average_sales,
            "most_popular_product": most_popular_product,
            "most_popular_quantity": most_popular_quantity,
        }
        return metrics

    def filter_data(self, condition):
        
        if self.data is None:
            print("Please load a dataset first.")
            return None

        filtered_data = self.data.copy()

        if "category" in condition and condition["category"]:
            filtered_data = filtered_data[
                filtered_data["Category"].str.lower()
                == condition["category"].strip().lower()
            ]

        if "start_date" in condition and condition["start_date"]:
            start_date = pd.to_datetime(condition["start_date"], errors="coerce")
            if pd.isna(start_date):
                print("Invalid start date. Use YYYY-MM-DD.")
                return None
            filtered_data = filtered_data[filtered_data["Date"] >= start_date]

        if "end_date" in condition and condition["end_date"]:
            end_date = pd.to_datetime(condition["end_date"], errors="coerce")
            if pd.isna(end_date):
                print("Invalid end date. Use YYYY-MM-DD.")
                return None
            filtered_data = filtered_data[filtered_data["Date"] <= end_date]

        return filtered_data

    def display_summary(self):
        
        metrics = self.calculate_metrics()
        if metrics is None:
            return

        print("\n" + "=" * 48)
        print("             RETAIL SALES SUMMARY")
        print("=" * 48)
        print("Number of sales records :", len(self.data))
        print("Total sales             : {:.2f}".format(metrics["total_sales"]))
        print("Average sale per record : {:.2f}".format(metrics["average_sales"]))
        print(
            "Most popular product    : {} ({} units)".format(
                metrics["most_popular_product"],
                metrics["most_popular_quantity"],
            )
        )
        print("\nSales by category:")
        category_sales = self.data.groupby("Category")["Total Sales"].sum()
        print(category_sales.to_string())
        print("=" * 48)

    def show_visualizations(self):
        
        if self.data is None or self.data.empty:
            print("Please load a dataset first.")
            return

        os.makedirs("charts", exist_ok=True)
        sns.set_theme(style="whitegrid")

        
        category_sales = self.data.groupby("Category")["Total Sales"].sum()
        plt.figure(figsize=(9, 5))
        sns.barplot(x=category_sales.index, y=category_sales.values)
        plt.title("Total Sales by Product Category")
        plt.xlabel("Product Category")
        plt.ylabel("Total Sales")
        plt.xticks(rotation=25)
        plt.tight_layout()
        plt.savefig("charts/category_sales_bar_chart.png")
        

        
        daily_sales = self.data.groupby("Date")["Total Sales"].sum().sort_index()
        plt.figure(figsize=(10, 5))
        sns.lineplot(x=daily_sales.index, y=daily_sales.values, marker="o")
        plt.title("Retail Sales Trend Over Time")
        plt.xlabel("Date")
        plt.ylabel("Total Sales")
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.savefig("charts/sales_trend_line_graph.png")
       

        
        correlation = self.data[["Price", "Quantity Sold"]].corr()
        plt.figure(figsize=(6, 4))
        sns.heatmap(correlation, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
        plt.title("Correlation: Price and Quantity Sold")
        plt.tight_layout()
        plt.savefig("charts/price_quantity_heatmap.png")

        plt.show()
        plt.close()
         
        print("Charts saved in the 'charts' folder.")

    def display_filtered_data(self, filtered_data):
        
        if filtered_data is None:
            return
        if filtered_data.empty:
            print("No records matched that filter.")
            return

        print("\nFiltered sales records:")
        print(filtered_data.to_string(index=False))
        print("\nFiltered total sales: {:.2f}".format(
            np.sum(filtered_data["Total Sales"].to_numpy())
            
        ))


def main():
    print("=" * 48)
    print("       WELCOME TO RETAIL SALES DATA ANALYZER")
    print("=" * 48)

    analyzer = RetailAnalyzer()

    
    file_path = input(
        "\nEnter CSV file path (press Enter for retail_sales.csv): "
    ).strip()
    if file_path == "":
        file_path = "retail_sales.csv"

    if not analyzer.load_data(file_path):
        return

    analyzer.display_summary()

    
    while True:
        print("\nChoose an option:")
        print("1. Display summary")
        print("2. Filter by product category")
        print("3. Filter by date range")
        print("4. Show visualizations")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            analyzer.display_summary()

        elif choice == "2":
            print("\nAvailable categories:")
            categories = analyzer.data["Category"].unique()
            for category in categories:
                print("-", category)
            selected_category = input("Enter category name: ").strip()
            result = analyzer.filter_data({"category": selected_category})
            analyzer.display_filtered_data(result)

        elif choice == "3":
            start_date = input("Enter start date (YYYY-MM-DD): ").strip()
            end_date = input("Enter end date (YYYY-MM-DD): ").strip()
            result = analyzer.filter_data({
                "start_date": start_date,
                "end_date": end_date,
            })
            analyzer.display_filtered_data(result)

        elif choice == "4":
            analyzer.show_visualizations()

        elif choice == "5":
            print("Thank you for using the Retail Sales Data Analyzer. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
