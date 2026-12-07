a = list(map(int, input().split()))
b = list(map(int, input().split()))
ds = []
a1 = set(a)
b1 = set(b)
for i in range(len(a1)):
  for j in range(len(b1)):
    if a1[i] == b1[j]:
      ds.append(a1[i])
print(ds)