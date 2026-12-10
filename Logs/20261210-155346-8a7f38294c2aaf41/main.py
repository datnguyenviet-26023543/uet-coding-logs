n = int(input())
l = {}
for i in range(n):
  key,value = input().split()
  value = int(value)
  l[key]=value
k = int(input())
R = {}
for i in l:
  if l[i] > k:
    R[i] = l[i]
if not R:
  print('EMPTY')
else:
  for i in sorted(R):
    print(i,R[i])