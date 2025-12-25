# wihout gui
from collections import Counter

# الدوال الإحصائية
def calculate_mean(data):
    return sum(data) / len(data)

def calculate_median(data):
    n = len(data)
    mid = n // 2
    return (data[mid - 1] + data[mid]) / 2 if n % 2 == 0 else data[mid]

def calculate_mode(data):
    count = Counter(data)
    max_count = max(count.values())
    if max_count == 1:
        return "No Mode"
    return sorted([k for k, v in count.items() if v == max_count])

def calculate_midrange(data):
    return (min(data) + max(data)) / 2

def calculate_range(data):
    return max(data) - min(data)

def calculate_mad(data, mean):
    return sum(abs(x - mean) for x in data) / len(data)

def calculate_variance(data, mean):
    return sum((x - mean) ** 2 for x in data) / len(data)

def calculate_sample_variance(data, mean):
    return sum((x - mean) ** 2 for x in data) / (len(data) - 1)

def calculate_std_dev(variance):
    return variance ** 0.5

def calculate_sample_std_dev(variance, data):
    return (variance * (len(data) - 1) / len(data)) ** 0.5

def calculate_cv(std_dev, mean):
    return (std_dev / mean) * 100 if mean != 0 else 0

def calculate_quartiles(data):
    n = len(data)
    def median(sub):
        l = len(sub)
        m = l // 2
        return (sub[m - 1] + sub[m]) / 2 if l % 2 == 0 else sub[m]
    
    q1 = median(data[:n // 2])
    q3 = median(data[(n + 1) // 2:]) if n % 2 != 0 else median(data[n // 2:])
    return q1, q3

def calculate_iqr(q1, q3):
    return q3 - q1

def calculate_fences(q1, q3, iqr):
    return q1 - 1.5 * iqr, q3 + 1.5 * iqr

def detect_outliers(data, lower, upper):
    return [x for x in data if x < lower or x > upper]

def calculate_skewness(mean, median, std_dev):
    return (3 * (mean - median)) / std_dev if std_dev != 0 else 0

# البرنامج الرئيسي
def main():
    try:
        user_input = input("Enter numbers separated by spaces: ")
        data = sorted([int(i) for i in user_input.split()])
        
        mean = calculate_mean(data)
        median = calculate_median(data)
        mode = calculate_mode(data)
        midrange = calculate_midrange(data)
        range_ = calculate_range(data)
        mad = calculate_mad(data, mean)
        pop_variance = calculate_variance(data, mean)
        sample_variance = calculate_sample_variance(data, mean)
        pop_std_dev = calculate_std_dev(pop_variance)
        sample_std_dev = calculate_sample_std_dev(sample_variance, data)
        pop_cv = calculate_cv(pop_std_dev, mean)
        sample_cv = calculate_cv(sample_std_dev, mean)
        q1, q3 = calculate_quartiles(data)
        iqr = calculate_iqr(q1, q3)
        lower, upper = calculate_fences(q1, q3, iqr)
        outliers = detect_outliers(data, lower, upper)
        skewness = calculate_skewness(mean, median, pop_std_dev)

        print("\n🔍 Statistical Analysis Results 🔍")
        print(f"Sorted Data       : {data}")
        print(f"Mean              : {mean}")
        print(f"Median            : {median}")
        print(f"Mode              : {mode}")
        print(f"Range             : {range_}")
        print(f"Mid-Range         : {midrange}")
        print(f"Mean Abs. Dev.    : {mad}")
        print(f"Pop. Variance     : {pop_variance}")
        print(f"Sample Variance   : {sample_variance}")
        print(f"Pop. Std Dev.     : {pop_std_dev}")
        print(f"Sample Std Dev.   : {sample_std_dev}")
        print(f"Pop. CV (%)       : {pop_cv:.2f}%")
        print(f"Sample CV (%)     : {sample_cv:.2f}%")
        print(f"Q1                : {q1}")
        print(f"Q3                : {q3}")
        print(f"IQR               : {iqr}")
        print(f"Lower Fence       : {lower}")
        print(f"Upper Fence       : {upper}")
        print(f"Outliers          : {outliers}")
        print(f"Skewness          : {skewness}")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
