a = list(map(int, input().split()))
b = []
for i in range(len(a)):
  for j in range(len(a)):
    if a[i] == a[j]:
      b.append(a[i])
    else:
      b.append(a[i])
      
print(b)
