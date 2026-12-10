n = list(map(int,input().split()))
tang = True
giam = True
for i in range(len(n)-1):
  if n[i] > n[i+1]:
    tang = False
  elif n[i] < n[i+1]:
    giam = False
  elif n[i] == n[i+1]:
    tang,giam = False,False
if tang:
  print('Tang')
elif giam:
  print('Giam')
else:
  print('Vo danh')
  