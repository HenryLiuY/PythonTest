import math

def calculate_avg_max(numbers):
    if not numbers:  # 检查列表是否为空
        return math.nan
    avg = sum(numbers) / len(numbers)
    max_val = max(numbers)
    return {'average': avg, 'maximum': max_val}