s = input().split()
for i in s:
  while i in s and int(i) < len(s):
    if s[i] < s[i+1]:
      print("Tang")
    elif s[i] > s[i+1]:
      print("Giam")
    else:
      print("Vo danh")
    