def avg(scores: list[int]) -> float:
    return round(sum(scores) / len(scores), 2) if scores else 0.0

score = [1.5, 2.5, 3.5]
print(avg(score))