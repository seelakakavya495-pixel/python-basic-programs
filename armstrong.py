n = 153
org = n
sum = 0
while n > 0:
  digit = n % 10
  sum = sum + digit ** 3
  n = n // 10
if sum == org:
  print("Armstrong Number")
else:
  print("Not Armstrong Number") 
