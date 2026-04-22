# number guessing game
def least_difference(a, b, c):
    """Return the smallest difference between any two numbers
    among a, b and c.
    """
    diff1 = abs(a - b)
    diff2 = abs(b - c)
    diff3 = abs(a - c)
    return min(diff1, diff2, diff3)
    
print(
    least_difference(1, 10, 100),
    least_difference(1, 10, 10),
    least_difference(5, 6, 7),
)

def greet(who="Tina"):
    print("hello", who )

greet()
greet(who="marion")
greet("mum")

def age_president(age):
    return age >=35

print("can you be a president at 19",age_president(19))