ds = input().split()
k = int(input())
d = {}
for i in range(0,len(ds),2):
  key = ds[i]
  value = int(ds[i+1])
  if value > k:
    d[key] = value
print(d) 