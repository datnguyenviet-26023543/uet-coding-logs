def uses_only(word, available):
  word = word.lower()
  available = available.lower()
  for i in word:
    if i not in available:
      return False
  return True    
def uses_all(word,required):
  word = word.lower()
  required = required.lower()
  for i in required:
    if i not in required:
      return False
  return True  
def check_word(word,available,required):
  word = word.lower()
  available = available.lower()
  required = required.lower()
  if len(word)<4:
    return False
  if not uses_all(word,required):
    return False
  if not uses_only(word,available):
    return False
  return True  
def word_score(word,available):
  word = word.lower()
  available = available.lower()
  if len(word) ==4:
    score = 0
  else:
    score = len(word)
  if set(available).issubset(set(word)):
    score += 7
  return score  
    
available_letters = input().lower()
required_letters = input().lower()
n = int(input())
total = 0
for i in range (0,n):
  w = input().lower()
  if check_word(w,available_letters,required_letters):
    score = word_score(w,available_letters)
  else:
    score = 0
  total += score
  print(f"{w} {score}")
print(f"Total:{total}")