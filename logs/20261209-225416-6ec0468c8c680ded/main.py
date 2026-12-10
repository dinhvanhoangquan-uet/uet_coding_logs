def sum_scores_by_course(records):
  result = {}
  for a, b in records:
    result[a] = result.get(a, 0) + b
  return result
n = int(input())
records = []
for i in range(n):
  a, b = tuple(input().split())
  b = int(b)
  records.append((a, b))
s = sum_scores_by_course(records)
for k, v in s.items():
  print(k, v)
