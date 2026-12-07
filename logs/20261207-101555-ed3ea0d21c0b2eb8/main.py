s = list(map(int, input().split()))
d = {'positives': 0, 'negatives': 0, 'zeros': 0}
for x in s:
  if x > 0:
    d['positives'] += 1
  elif x < 0:
    d['negatives'] += 1
  else:
    d['zeros'] += 1
print(d)

