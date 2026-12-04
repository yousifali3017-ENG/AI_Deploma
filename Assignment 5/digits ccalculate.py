
def sum_digits(n):
    
    if n == 0:

        return 0
    
    if n > 0:

        return (n % 10) + sum_digits(n // 10)

#n = int(input("Enter your Number: ")) 

#print(sum_digits(n))
print(sum_digits(1234))
print(sum_digits(507))
print(sum_digits(9876))
print(sum_digits(5))
print(sum_digits(0))

print(sum_digits(85297))
