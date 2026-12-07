s = list(map(int, input().split()))
max_count = 0
for x in s:
  count = 0
  for i in s:
    if x == i:
      count += 1
    if count >= max_count:
      max_count = count
      print(x)
      