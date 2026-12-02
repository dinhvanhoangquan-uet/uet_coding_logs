def spbee(a, b, c):
  if not b in c:
    return c, 0
  
  


word = str(input)
word = word.lower()
chubatbuoc = str(input)
chubatbuoc = chubatbuoc.lower()
n = int(input())
for i in range(n):
  x = str(input())
  x = x.lower()
print(spbee(word, chubatbuoc, x))