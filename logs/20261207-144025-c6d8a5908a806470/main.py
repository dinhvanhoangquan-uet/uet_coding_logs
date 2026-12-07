a = list(map(int, input().split()))
b = list(map(int, input().split()))
ds = []
if len(a) == 0 or len(b) == 0:
  print("[]")
else:
  for i in range(len(a)):
    for j in range(len(b)):
      if a[i] == b[j] and a[i] not in ds:
        ds.append(a[i])
print(ds)