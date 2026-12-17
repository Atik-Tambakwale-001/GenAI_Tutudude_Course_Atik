import numpy as np

# create sales numpy array using array() method
sales = np.array([1200,1500,900,2000,1800,1700,1600])

# 1. Total weekly sales using sum() method
total_sales = np.sum(sales)

# 2. Average daily sales using mean() method
avg_sales = np.mean(sales)

# 3. Highest and lowest sales day (using 1-based Day numbers) using argmax() and argmin() methods
highest_day = np.argmax(sales) + 1
lowest_day = np.argmin(sales) + 1

# 4. Standard deviation of sales (population std, ddof=0) using std() method
std_sales = np.std(sales)

# 5. Days where sales were above average
above_avg_indices = np.where(sales > avg_sales)[0]
above_avg_days = above_avg_indices + 1
above_avg_sales = sales[above_avg_indices]

print("Total Weekly Sales:", total_sales)
print("Average Daily Sales:", round(avg_sales, 2))
print(f"Highest Sales Day: Day {highest_day} (Sales: {sales[highest_day - 1]})")
print(f"Lowest Sales Day: Day {lowest_day} (Sales: {sales[lowest_day - 1]})")
print("Standard Deviation of Sales:", round(std_sales, 2))
print("Days Above Average:", above_avg_days)
print("Sales on Above-Average Days:", above_avg_sales)