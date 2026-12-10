def sum_scores_by_course(records: list):
  result = {}
  for course, score in records:
    result[course] = result.get(course, 0) + int(score)
  return result

  
n = int(input())
for i in range(n):
  s = tuple(input().split())
print(sum_scores_by_course(s))