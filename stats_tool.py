def mean(values):
    """
    Bu funksiya ədədi ortanı hesablayır.
    Values parametrindən istifadə edirik və bu listdir.
    Orta ədədi qaytarır.
    """
    if not values:
        raise ValueError("This list cannot be empty")
    sm_list=sum(values)
    count=len(values)
    return sm_list/count
def median(values):
    """
    Bu funksiya medianı hesablayır.
    Values parametri istifadə olunur.
    Medianı qaytarır.
    """
    sorted_values=sorted(values)
    if not values:
        raise ValueError("This list cannot be empty")
    if len(values)%2==1:
        median=sorted_values[len(values)//2]
    else:
        median=(sorted_values[len(values)//2]+sorted_values[(len((values))//2)-1])/2
    return median
def variance(values):
    new_list=[]
    if not values:
        raise ValueError("This list cannot be empty")
    for i in values:
        new_num=i-mean(values)
        new_num=new_num**2
        new_list.append(new_num)
    finalnew_lst=sum(new_list)/len(new_list)
    return finalnew_lst
def std_dev(values, sample=True):
    """
    Verilmiş ədədlər siyahısının standart kənarlaşmasını hesablayır.
    Parametrlər:
    values: Ədədlərdən ibarət siyahı.
    sample: True olduqda n-1-ə, False olduqda n-ə bölür.
    Qaytarır:
    Hesablanmış standart kənarlaşma qiymətini.
    """
    if not values:
        raise ValueError("This list cannot be empty")

    if sample and len(values) < 2:
        raise ValueError("At least two values are required for sample standard deviation")

    average = mean(values)

    squared_differences = []

    for i in values:
        difference = i - average
        squared_differences.append(difference ** 2)

    if sample:
        variance_result = sum(squared_differences) / (len(values) - 1)
    else:
        variance_result = sum(squared_differences) / len(values)

    return variance_result ** 0.5
def min_max(values):
    """
    Verilmiş siyahıdakı minimum və maksimum qiymətləri tapır.
    Parametrlər:
        values: Ədədlərdən ibarət siyahı.
    Qaytarır:
        Minimum və maksimum qiymətlərdən ibarət tuple.
    """
    if not values:
        raise ValueError("This list cannot be empty")

    minimum = min(values)
    maximum = max(values)

    return minimum, maximum
def correlation(x, y):
    """
    İki ədədi siyahı arasındakı Pearson korrelyasiya əmsalını hesablayır.

    Parametrlər:
        x: Birinci ədədlər siyahısı.
        y: İkinci ədədlər siyahısı.

    Qaytarır:
        -1 və +1 arasında korrelyasiya əmsalı.
    """
    if not x or not y:
        raise ValueError("This list cannot be empty")

    if len(x) != len(y):
        raise ValueError("Lists' length must be same size")

    mean_x = mean(x)
    mean_y = mean(y)

    numerator = 0
    sum_x_squared = 0
    sum_y_squared = 0

    for i in range(len(x)):
        diff_x = x[i] - mean_x
        diff_y = y[i] - mean_y

        numerator += diff_x * diff_y
        sum_x_squared += diff_x ** 2
        sum_y_squared += diff_y ** 2

    denominator = (sum_x_squared * sum_y_squared) ** 0.5

    if denominator == 0:
        raise ValueError("Korrelyasiya hesablana bilmir: dəyişənlərdən biri sabitdir")

    return numerator / denominator
def average_all(*args):
    """
    İstənilən sayda ədədin ədədi ortasını hesablayır.

    Parametrlər:
        *args: İstənilən sayda ədəd.

    Qaytarır:
        Verilmiş ədədlərin ədədi ortasını.
    """
    if not args:
        raise ValueError("At least one number must be inputed")

    total = sum(args)
    count = len(args)

    return total / count
def report(data, **options):
    """
    Verilmiş məlumatlar üçün statistik hesabat hazırlayır.

    Parametrlər:
        data: Ədədlər siyahısı.
        **options: Hesabatın əlavə parametrləri.

    Qaytarır:
        Statistik nəticələrdən ibarət lüğət.
    """
    if not data:
        raise ValueError("This list cannot be empty")

    round_to = options.get("round_to", 2)
    show_median = options.get("show_median", True)

    result = {
        "Mean": round(mean(data), round_to),
        "Standard Deviation": round(std_dev(data, sample=False), round_to)
    }

    if show_median:
        result["Median"] = round(median(data), round_to)

    return result