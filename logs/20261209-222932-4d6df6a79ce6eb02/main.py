def sum_scores_by_course(records):
  result = {}
  for course, score in records:
    result[course] = result.get(course, 0) + int(score)
  return result


n = int(input())
record = []
for i in range(n):
  course, score = input(), int(input())
  record.append((coure, score))
print(sum_scores_by_course(record))