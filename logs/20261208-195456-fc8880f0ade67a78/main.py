s = list(map(int, input().split()))
for i in s[:len(s)-1:1]:
  dem1 = 0
  if s[i] < s[i+1]:
    dem1 += 1
  if dem1 == len(s) - 1:
    print("Tang")
    
    