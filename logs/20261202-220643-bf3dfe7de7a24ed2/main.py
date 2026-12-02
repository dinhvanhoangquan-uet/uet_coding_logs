def spbee(a, b, c):
  if not b in c or len(c) < 4:
    return c, 0
  else:
    if len(c) == 4:
      return c, 1
    else:
      diem = len(c)
      if len(set(a)) == len(set(c)):
        diem += len(a)
      return c, diem
    
  
  


word = str(input)
word = word.lower()
chubatbuoc = str(input)
chubatbuoc = chubatbuoc.lower()
n = int(input())
for i in range(n):
  x = str(input())
  x = x.lower()
print(spbee(word, chubatbuoc, x))