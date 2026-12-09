ds = input().split()
k = int(input())
d = {}
for i in ds:
  if i > k:
    d.append(i-1)
print(d) 