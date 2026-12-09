s = input().split()
while i in s:
  i = int(i)
  if s[i] < s[i+1]:
    print("Tang")
  elif s[i] > s[i+1]:
    print("Giam")
  else:
    print("Vo danh")
