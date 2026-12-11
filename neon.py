n = 9
square = n * n
sum = 0
temp = square
while temp > 0:
  digit = temp % 10
  sum = sum + digit
  temp=temp // 10
if sum == n:
  print("Neon Number")
else:
  print("Not Neon Number")
