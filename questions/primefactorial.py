def is_prime(num):
    if num < 2:
        return False
    for i in range (2,int(num**0.5)+1):
        if num % i == 0:
            return False 
    return True
    
def prime_factorial(n):
    result=1
    for i in range(2,n+1):
        if is_prime(i):
            result*=i
    return result
    
n=int(input("enter "))
print("prime factorial is",prime_factorial(n))



# def is_prime(num):
#     if num < 2:
#         return False
#     for i in range(2, int(num ** 0.5) + 1):
#         if num % i == 0:
#             return False
#     return True

# def prime_factorial(n):
#     result = 1
#     for i in range(2, n + 1):
#         if is_prime(i):
#             result*=i
#     return result

# # Input from user
# n = int(input("Enter a number: "))

# # Output result
# print("Prime factorial of", n, "is:", prime_factorial(n))