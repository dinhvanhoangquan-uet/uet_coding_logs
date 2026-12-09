s = input().split()
ds = []
for i in s:
  ds.append(i)
  while i in s and len(ds) < len(s):
    if s[i] < s[i+1]:
      print("Tang")
    elif s[i] > s[i+1]:
      print("Giam")
    else:
      print("Vo danh")
    