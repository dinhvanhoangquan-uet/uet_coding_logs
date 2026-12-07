s = input().split()
d = {}
for i in range(0, len(s), 2):
  key = s[i]
  value = s[i+1]
  d[value] = key
print(d)