s = input().split()
d = {}
for item in s:
  key, value = item.split(":",1)
  if key not in d:
    d[key] = []
  d[key].append(value)
print(d)
  
