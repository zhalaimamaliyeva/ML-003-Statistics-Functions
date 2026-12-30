from stats_tools import mean, median, variance, std_dev, min_max, correlation
from ml_tools import min_max_scale, standardize, train_test_split, accuracy
import statistics

# Mean
assert mean([2, 4, 6]) == 4
assert mean([10, 20]) == 15

# Median
assert median([1, 3, 5]) == 3
assert median([1, 2, 3, 4]) == 2.5

# Variance
assert variance([2, 4, 6]) == 2.6666666666666665
assert abs(variance([1, 3, 5]) - 2.6666666666666665) < 0.000001
# Standard deviation
assert abs(std_dev([2, 4, 6], sample=True) - statistics.stdev([2, 4, 6])) < 0.000001
assert abs(std_dev([2, 4, 6], sample=False) - statistics.pstdev([2, 4, 6])) < 0.000001

# Min and Max
assert min_max([3, 1, 5]) == (1, 5)
assert min_max([10, 20]) == (10, 20)

# Correlation
assert abs(correlation([1, 2, 3], [2, 4, 6]) - 1.0) < 0.000001
assert abs(correlation([1, 2, 3], [6, 4, 2]) + 1.0) < 0.000001

# Min-Max Scaling
assert min_max_scale([10, 20, 30]) == [0.0, 0.5, 1.0]
assert min_max_scale([5, 5, 5]) == [0.0, 0.0, 0.0]

# Standardization
assert abs(mean(standardize([10, 20, 30]))) < 0.000001
assert abs(std_dev(standardize([10, 20, 30]), sample=False) - 1.0) < 0.000001

# Train-Test Split
train, test = train_test_split(list(range(10)), seed=42)
assert len(train) + len(test) == 10

train2, test2 = train_test_split(list(range(10)), seed=42)
assert train == train2 and test == test2

# Accuracy
assert accuracy([1, 0, 1], [1, 0, 1]) == 100
assert accuracy([1, 0, 1], [1, 1, 1]) == 66.66666666666666

print("All tests passed successfully!")

# Empty list tests
for function in [mean, median, variance, min_max]:
    try:
        function([])
        assert False, "ValueError gözlənilirdi"
    except ValueError:
        pass

print("Empty list tests passed!")
try:
    std_dev([])
    assert False
except ValueError:
    pass

try:
    correlation([], [])
    assert False
except ValueError:
    pass
try:
    train_test_split([1, 2, 3], test_ratio=1.5)
    assert False
except ValueError:
    pass

# Comparison with Python statistics module

numbers = [2, 4, 6, 8, 10]

assert mean(numbers) == statistics.mean(numbers)

assert median(numbers) == statistics.median(numbers)

assert abs(variance(numbers) - statistics.pvariance(numbers)) < 0.000001

assert abs(std_dev(numbers, sample=True) - statistics.stdev(numbers)) < 0.000001

print("Statistics module comparison passed!")