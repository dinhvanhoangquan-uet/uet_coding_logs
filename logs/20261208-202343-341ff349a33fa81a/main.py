s = list(map(int, input().split()))
ds = []
for i in range(1, len(s)-2):
  if s[i-1] < s[i] < s[i+1]:
    ds.append(s[i])
print(sum(ds))