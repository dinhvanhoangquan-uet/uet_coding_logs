a = list(map(int, input().split()))
b = list(map(int, input().split()))
ds = []
for i in range(len(a)):
  for j in range(len(b)):
    if a1[i] == b1[j]:
      ds.append(a1[i])
print(ds)