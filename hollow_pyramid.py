n = 5
for i in range(1, n + 1):
  for j in range(1, n - i + 1):
    print(" ", end = " ")
  for j in range(1, i * 2):
    if j == 1 or j == i * 2 - 1 or i == n:
      print("*", end = " ")
    else:
      print(" ", end = " ")
  print()
