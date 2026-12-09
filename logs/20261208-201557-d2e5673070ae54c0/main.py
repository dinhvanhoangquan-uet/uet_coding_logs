s = list(map(int, input().split()))
dem1 = 0
dem2 = 0
for i in range(len(s)-1):
  if s[i] < s[i+1]:
    dem1 += 1
  elif s[i] > s[i+1]:
    dem2 += 1
if dem1 == len(s)-1:
  print("Tang")
elif dem2 == len(s)-1:
  print("Giam")
else:
  print("Vo danh")
    
    