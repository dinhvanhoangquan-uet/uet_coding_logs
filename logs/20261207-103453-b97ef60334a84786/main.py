s = list(map(int, input().split()))
max_count = 0
ans = None
for x in s:
  count = 0
  for i in s:
    if x == i:
      count += 1
  if count > max_count or (count == max_count and x < ans):
    max_count = count
    ans = x
print(ans)
      