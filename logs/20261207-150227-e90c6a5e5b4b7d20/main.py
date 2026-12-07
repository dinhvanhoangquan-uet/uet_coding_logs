ds = input().split()
k = int(input())
d = {}
for i in range(0, len(ds), 2):
  key = i
  if i > k:
    d[key] = i + 1
print(d) 