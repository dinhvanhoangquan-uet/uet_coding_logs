ds = input().split()
k = int(input())
d = {}
for i in ds[::2]:
  if i > k:
    d.append(i-1)
print(d) 