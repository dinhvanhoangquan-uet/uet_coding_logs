ds = tuple(input().split())
k = int(input())
d = {}
for i in range(ds[1::2]):
  if i >= k:
    for j in range(ds[::2]):
      d[j] = i
print(d)
