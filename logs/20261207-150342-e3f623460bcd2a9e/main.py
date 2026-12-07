ds = input().split()
k = int(input())
d = {}
for i in range(0, len(ds), 2):
  if i > k:
    d[ds[i]] = ds[i+1]
print(d) 