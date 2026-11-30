# Day 29: Descriptive Statistics from Scratch + NumPy Verification
# Write your implementation here once Stage 1 Q&A is complete.
import math

normal_pressures = [198.0, 200.5, 201.0, 199.5, 200.0, 202.0, 199.0, 200.0]
pressures_with_outlier = [198.0, 200.5, 201.0, 199.5, 200.0, 202.0, 199.0, 200.0, 310.0]

def calc_mean(data:list[float]) -> float:
     total = 0
     for n in data:
        total +=n
     return total/len(data)


def calc_median(data:list[float]) -> float:
     copy_list = sorted(data)
     n= len(copy_list)
     mid = n//2
     if n % 2 == 0:
         return (copy_list[mid-1]+copy_list[mid])/2
     else:
        return copy_list[mid]

def calc_variance(data:list[float]) -> float:
     mean = calc_mean(data)
     variance = [(x-mean)**2 for x in data]
     return calc_mean(variance)


def calc_std(data:list[float]) -> float:
    return math.sqrt(calc_variance(data))

def find_outliers(data:list[float],threshold:float=2.0) -> list[float]:
       mean = calc_mean(data)
       std = calc_std(data)
       print(f"Mean - {mean}")
       print(f"Std - {std}")
       return [x for x in data if abs((x - mean) / std) > threshold]


print(find_outliers(normal_pressures))
print(find_outliers(pressures_with_outlier))