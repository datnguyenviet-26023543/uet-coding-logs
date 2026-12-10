n = input().split()
dict = {}
for i in n:
  if i not in dict:
    dict[i] =1
  else:
    dict[i] +=1
print(dict)    