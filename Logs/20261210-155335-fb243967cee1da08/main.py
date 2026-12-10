# Write your code here
try:
  n = list(map(int,input().split()))
  m = list(map(int,input().split()))
  x = []
  for i in n:
    if i in m and i not in x:
      x.append(i)
  print(x)
except:
  print([])