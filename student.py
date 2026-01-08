import numpy
import pandas
path = r"C:\Users\shaik\OneDrive\Documents\student.csv"
with open(path,"r") as file:
    print(file.read())

res = pandas.read_csv(path)
print("\nOriginal Data: \n", res)
res.fillna(0, inplace=True)

marks = res[["maths","english","science"]].to_numpy()
total_marks = numpy.sum(marks, axis=1)
average_marks = numpy.mean(marks, axis=1)
res["total"] = total_marks
res["average"] = average_marks
grades = []
for i in average_marks:
    if i >= 85:
        grades.append("A")
    elif i >= 70:
        grades.append("B")
    elif i >= 50:
        grades.append("C")
    else:
        grades.append("Fail")
res["grade"] = grades
topper = res[res["average"] == res["average"].max()]
second_topper = res.nlargest(2, "average").iloc[1]
failed = res[res["grade"] == "fail"]
# final_excel_path = r"C:\Users\shaik\OneDrive\Documents\final_report.xlsx"
# res.to_excel(final_excel_path, index=False)

print("\nFinal Report:\n", res)
print("\nTopper:\n", topper)
print("\nsecond_Topper:\n", second_topper)
print("\nFailed Students:\n", failed)
print("\nExcel file saved successfully at:")
# print(final_excel_path)
print()
res1 = pandas.read_csv("student.csv")
print(res1)
print()
res.to_csv("student.csv", index=False)
print()
res = pandas.read_excel(r"C:\Users\shaik\OneDrive\Documents\final_report.xlsx")
print(res)
print()
print(res.head())
print()
print(res.tail())
print()
res.info()
print()
print(res.describe())
print()

print(res1)
print(res)
print()
res.groupby("total").sum()
res["squre"] = res["total"].apply(lambda x : x**2)
print(res)
res["maths"].corr(res["science"])

# print(res)
# print()
# print(res.iloc[0])
# print(res.iloc[1])
# print(res.iloc[0,1])
# print()
# print(res.iloc[0:3])
# print()
print(res.iloc[0:3, 1:3])
# print(res.loc["ismail"])
print()
print()
import pandas as pd

# Step 1: Read CSV
sales = pd.read_csv("sales.csv")

# Step 2: Preview data
print(sales.head())

# Step 3: Add a Total column (Units Sold * Unit Price)
sales["Total"] = sales["Units Sold"] * sales["Unit Price"]

# Step 4: Summary statistics
print(sales.describe())

# Step 5: Total sales per product
product_sales = sales.groupby("Product")["Total"].sum().sort_values(ascending=False)
print("\nTotal Sales per Product:\n", product_sales)

# Step 6: Total sales per region
region_sales = sales.groupby("Region")["Total"].sum()
print("\nTotal Sales per Region:\n", region_sales)

# Step 7: Top-selling product
top_product = product_sales.idxmax()
print("\nTop-selling product:", top_product)

# Step 8: Filter high-value sales (Total > 1000)
high_sales = sales[sales["Total"] > 1000]
print("\nHigh-value sales:\n", high_sales)

# Step 9: Save the analyzed data
sales.to_csv("sales_analysis.csv", index=False)

