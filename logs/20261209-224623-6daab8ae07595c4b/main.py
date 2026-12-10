def sum_scores_by_course(records):
  result = {}
  for course, score in records:
    result[course] = result.get(course, 0) + score
  return result
n = int(input())
record = []
for i in range(n):
  course, score = tuple(input().split())
  score = int(score)
  record.append((course, score))
result = sum_scores_by_course(record))
for k, v in a.items():
  print(k, v)
