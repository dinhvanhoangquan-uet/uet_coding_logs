a = list(map(int, input().split()))
b = list(map(int, input().split()))
ds = []
if a == [] or b == []:
  print("[]")
else:
  for i in range(len(a)):
    for j in range(len(b)):
      if a[i] == b[j] and a[i] not in ds:
        ds.append(a[i])
print(ds)