name = input()
sinh_nhat = input().split('-')
current_year = int(input())
tuoi = current_year - int(sinh_nhat[2])
dict ={}
if tuoi >0:
  dict['name'] = name
  dict['age'] = tuoi
  print(dict)
else:
  print(f"Calculated age is negative ({tuoi})!")