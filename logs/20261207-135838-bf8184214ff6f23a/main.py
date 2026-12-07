s = list(input().split())
d = {}
value = 0
for x in s:
  d[x] = d.get(x, 0) + 1
print(d)