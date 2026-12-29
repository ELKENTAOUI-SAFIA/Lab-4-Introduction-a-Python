def calculate_metrics(numbers):
    total = sum(numbers)
    count = len(numbers)
    average = total / count if count > 0 else 0
    return {"total": total, "average": average}

data = [12, 45, 67, 89, 23, 56]
result = calculate_metrics(data)
print(f"Data: {data}")
print(f"Résultats: {result}")
