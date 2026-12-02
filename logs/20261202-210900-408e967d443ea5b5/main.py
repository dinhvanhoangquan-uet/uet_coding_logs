def uses_only(word: str, available: str) -> bool:
  return set(word.lower()) <= set(available.lower())
def uses_all(word: str, required: str) -> bool:
  return set(required.lower()) <= set(word.lower())
 
word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))