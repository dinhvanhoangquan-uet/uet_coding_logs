n = list(map(int, input().split()))
for i in range(len(n)):
  if i >= 1:
    n[i] = n[i] + n[i-1]
print(n)