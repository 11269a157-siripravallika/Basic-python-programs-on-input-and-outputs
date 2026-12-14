# Algorithm development - mathematical problems
n = int(input("Enter n: ")) 
# Sum of first n natural numbers
s = 0
  for i in range(1, n + 1):     
    s += i
print("Sum of first", n, "natural numbers =", s) 
# Factorial
fact = 1
for i in range(1, n + 1):    
  fact *= i
print("Factorial of", n, "=", fact) 
# Prime check 
if n <= 1:    print(n, "is Not Prime")
  else:   
    is_prime = True    
    i = 2    
    while i * i <= n:     
      if n % i == 0:            
        is_prime = False          
        break         
        i += 1    
  print(n, "is Prime" if is_prime else "is Not Prime")     
