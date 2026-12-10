def sum_scores_by_course(records):
  result = {}
  for course, score in records:
    result[course] = result.get(course, 0) + score
  for k, v in result.items():
    return k, v
n = int(input())
record = []
for i in range(n):
  course, score = tuple(input().split())
  score = int(score)
  record.append((course, score))
print(*sum_scores_by_course(record))
