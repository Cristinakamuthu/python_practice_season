def is_even(x):
    if x % 2 == 0:
        return True
    else:
        return False
    

# def bigger_absolute(a,b):
#     x = abs(a)
#     y = abs(b)

    # return max(x,y)
# return  he number with the biggest absolute value not the biggest number !!!
# alors,
def bigger_absolute(a,b):
    if abs(a) > abs(b):
        return a
    else:
        return b

# print(bigger_absolute(-1000,34))

def what_to_wear(temp):
    if temp < 10:
        return "wear a coat"
    elif 10 <= temp <= 20:
        return "wear a sweater"
    else:
        return "T-shirt is fine"
    
# 4
def is_between(x):
    return  34<=x<= 64
       
# 5
def exactly_one(a,b,c):
    return a + b + c == 1
# 6
def should_hit(player_total):
    if player_total < 17:
        return True
    else:
        return False
# 7
# def maximum(a,b,c):
#     x = abs(a)
#     y = abs(b)
#     z = abs(c)

#     if x > y and z:
#         return x
#     elif y > x and z:
#         return y
#     elif z > y and x:
#         return z
# print(maximum(12,34,23))
# correct
def maximum(a,b,c):
    biggest = a

    if b > biggest:
        biggest = b
    if c > biggest:
        biggest = c
    return biggest

def is_leap(year):
    if year % 4 and 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    else:
        return False
    
# print(is_leap(1900))
""" dear chat gpt in the function above, based on my calculations and conclusions, i feel like the equation should just be if year% 4 == 0 return True else: false , rather than all that code i have written above"""
#9
def at_least_two(a,b,c):
    return a + b + c >=2 
 

# Program excercise:
def is_admitted(math_score, english_score, portfolio, coding_experience, competition):
    return math_score>= 70 and english_score >= 60 and portfolio + coding_experience + competition >=1 or math_score >=90

print(is_admitted(96,45,portfolio=False,coding_experience=False,competition=False))


