s = input().split()
d = {}
for item in s:
  key, value = item.split(" ", 1)
  if value not in d:
    d[value] = []
  d[value].append(key)