n = map(int,input().split())
d1 = []
d2 = []
for i in n:
  if i not in d1 and i % 2 == 0:
    d1.append(i)
  if i not in d2 and i %2 != 0:
    d2.append(i)
print(tuple(d1),tuple(d2),sep = '\n')    
  
