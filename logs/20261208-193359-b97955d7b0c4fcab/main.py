s = input().split()
for i in ds:
  i = int(i)
  if s[i] < s[i+1]:
    print("Tang")
  elif s[i] > s[i+1]:
    print("Giam")
  else:
    print("Vo danh")
