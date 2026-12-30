from stats_tools import mean, median, variance, std_dev, min_max, correlation
from ml_tools import min_max_scale
from ml_tools import min_max_scale, standardize
from ml_tools import min_max_scale, standardize, train_test_split
from ml_tools import min_max_scale, standardize, train_test_split, accuracy

numbers = [10, 20, 30, 40, 50]

print("Mean:", mean(numbers))
print("Median:", median(numbers))
print("Variance:", variance(numbers))
print("Standard Deviation:", std_dev(numbers))
print("Minimum and Maximum:", min_max(numbers))
rows = [
    {"species": "setosa", "petal_length": 1.4},
    {"species": "versicolor", "petal_length": 4.2},
    {"species": "virginica", "petal_length": 5.5}
]

sorted_rows = sorted(rows, key=lambda row: row["petal_length"])
print("Sorted rows:", sorted_rows)

numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print("Squared numbers:", squared)

numbers = [1, 2, 3, 4, 5, 6]
filtered = list(filter(lambda x: x > 3, numbers))
print("Filtered numbers:", filtered)

values = [10, 20, 30, 40, 50]

print("Standardized values:", standardize(values))

rows = list(range(1, 11))

train, test = train_test_split(rows)

print("Training data:", train)
print("Testing data:", test)
print("Total rows:", len(train) + len(test))

y_true = [1, 0, 1, 1, 0]
y_pred = [1, 0, 0, 1, 0]

print("Accuracy:", accuracy(y_true, y_pred), "%")

import csv

with open("iris.csv", "r") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

print("Number of rows:", len(rows))
print("First row:", rows[0])

numeric_columns = [
    "sepal_length",
    "sepal_width",
    "petal_length",
    "petal_width"
]

for row in rows:
    for column in numeric_columns:
        row[column] = float(row[column])

from stats_tools import mean, median, std_dev, min_max
print("\nSTATISTICS TABLE")
print("-" * 75)
print(f"{'Column':<15} {'Mean':<10} {'Median':<10} {'Std Dev':<10} {'Min':<10} {'Max':<10}")

for column in numeric_columns:
    values = [row[column] for row in rows]

    minimum, maximum = min_max(values)

    print(
        f"{column:<15} "
        f"{mean(values):<10.2f} "
        f"{median(values):<10.2f} "
        f"{std_dev(values, sample=True):<10.2f} "
        f"{minimum:<10.2f} "
        f"{maximum:<10.2f}"
    )
petal_lengths = [row["petal_length"] for row in rows]
petal_widths = [row["petal_width"] for row in rows]

result = correlation(petal_lengths, petal_widths)

print("\nPetal Length and Petal Width Correlation:", round(result, 4))
