def uses_only(word: str, available: str) -> bool:
  for i in word:
    if i not in available:
      return False
  return True   
    # Add your code here

def uses_all(word: str, required: str) -> bool:
  for i in required:
    if i not in word:
      return False
  return True   
    # Add your code here

word = input().lower()
letters = input().lower()
print(uses_only(word, letters))
print(uses_all(word, letters))