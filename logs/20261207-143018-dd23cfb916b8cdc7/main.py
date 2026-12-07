s = list(input().split())
d = {}
for x in s:
  d[x] = d.get(x, 0) + 1
print(d)