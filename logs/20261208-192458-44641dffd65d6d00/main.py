ds = input().split()
k = int(input())
d = {}
for i in range(1, len(ds), 2):
  if i > k:
    d[i-1] = d.get(i, 0) +1
print(d) 