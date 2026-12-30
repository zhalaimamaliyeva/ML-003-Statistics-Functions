def min_max_scale(values):
    """
    Verilmiş ədədləri 0 və 1 aralığına uyğunlaşdırır.

    Parametrlər:
        values: Ədədlərdən ibarət siyahı.

    Qaytarır:
        0 və 1 arasında miqyaslandırılmış yeni siyahı.
    """
    if not values:
        raise ValueError("This list cannot be empty")

    minimum = min(values)
    maximum = max(values)

    if minimum == maximum:
        return [0.0 for value in values]

    scaled_values = []

    for value in values:
        scaled_value = (value - minimum) / (maximum - minimum)
        scaled_values.append(scaled_value)

    return scaled_values

from stats_tools import mean, std_dev


def standardize(values):
    """
    Verilmiş ədədləri Z-score metodu ilə standartlaşdırır.

    Parametrlər:
        values: Ədədlərdən ibarət siyahı.

    Qaytarır:
        Standartlaşdırılmış yeni siyahı.
    """
    if not values:
        raise ValueError("This list cannot be empty")

    average = mean(values)
    standard_deviation = std_dev(values, sample=False)

    if standard_deviation == 0:
        raise ValueError("Standart deviation cannot be zero")

    standardized_values = []

    for value in values:
        z_score = (value - average) / standard_deviation
        standardized_values.append(z_score)

    return standardized_values

import random


def train_test_split(rows, test_ratio=0.2, seed=42):
    """
    Dataseti training və testing hissələrinə bölür.

    Parametrlər:
        rows: Dataset sətirlərindən ibarət siyahı.
        test_ratio: Testing üçün ayrılacaq hissənin faizi.
        seed: Eyni nəticəni təkrar əldə etmək üçün istifadə olunur.

    Qaytarır:
        Training və testing siyahılarından ibarət tuple.
    """
    if len(rows) < 2:
        raise ValueError("Ən azı iki sətir olmalıdır")

    if not 0 < test_ratio < 1:
        raise ValueError("test_ratio 0 və 1 arasında olmalıdır")

    shuffled_rows = rows.copy()

    generator = random.Random(seed)
    generator.shuffle(shuffled_rows)

    test_size = max(1, int(len(rows) * test_ratio))

    train_rows = shuffled_rows[test_size:]
    test_rows = shuffled_rows[:test_size]

    return train_rows, test_rows

def accuracy(y_true, y_pred):
    """
    Modelin proqnozlarının dəqiqlik faizini hesablayır.

    Parametrlər:
        y_true: Həqiqi nəticələr.
        y_pred: Modelin proqnozları.

    Qaytarır:
        Düzgün proqnozların faizini.
    """
    if not y_true or not y_pred:
        raise ValueError("This list cannot be empty")

    if len(y_true) != len(y_pred):
        raise ValueError("Lists' length must be same size")
    correct = 0

    for i in range(len(y_true)):
        if y_true[i] == y_pred[i]:
            correct += 1

    return (correct / len(y_true)) * 100