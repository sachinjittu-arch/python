r=int(input())

def is_prime(r):
    if r <= 1:
        return False  
    for i in range(2, int(r**0.5) + 1):  
        if r % i == 0:
            return False  
    return True 


if is_prime(r):
    print(r,"is prime")
else:
    print(r,"is non prime")