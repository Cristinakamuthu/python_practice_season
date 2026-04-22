hands = [
    ['J', 'Q', 'K'],
    ['2', '2', '2'],
    ['6', 'A', 'K'], # (Comma after the last element is optional)
]
# (I could also have written this on one line, but it can get hard to read)
hands = [['J', 'Q', 'K'], ['2', '2', '2'], ['6', 'A', 'K']]

x = 12.86579
c = 12 + 3j
# x.bit_length
# x.bit_length()
# print(c.imag)

# help(x.bit_length)

# help(list.append)

x = 0.125
# print(x.as_integer_ratio())

#  LOOPS AND LIST COMPREHENSIONS!!!!!!

planets = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']

# for planet in planets:
    # print( planet, end=' ')

s = 'steganograpHy is the practicE of conceaLing a file, message, image, or video within another fiLe, message, image, Or video.'
msg = ''
# print all the uppercase letters in s, one at a time
# while == as long as this condition is true 
i = 3
while i < 10:
    print(i, end='')
    i +=1
# as long as i is less than 10 print i.. though it will print the currently saved i forever hence we add the last expression which adds 1 to the preceeding number, adding to the point i reaches 9 then it stops

numbers= [ 1,2,3,4,5,6,7]
evens = [n for n in numbers if n % 2 == 0]
print(evens)

numbers = [1,2,3,4,5,6,7,8,9]
result = [n**2 for n in numbers if n % 2 == 0]
print(result)

names = ["mario","cristina","peach"]
upper_names = [name.upper() for name in names]
print(upper_names)

numbers=[1,2,3,4]

labels =["even" if n%2 == 0 else "odd" for n in numbers]
print(labels)

# def has_lucky_number(nums):
#     return any([num % 7== 0 for num in nums])

nums = [3,7,10,14,21]
print(any([num % 7 == 0 for num in nums]))

def select_second(L):
    """Return the second element of the given list. If the list has no second
    element, return None.
    """
    if len(L) > 2:
        return L[1]
    else:
        return None
    
def purple_shell(racers):
    """Given a list of racers, set the first place racer (at the front of the list) to last
    place and vice versa.
    
    >>> r = ["Mario", "Bowser", "Luigi"]
    >>> purple_shell(r)
    >>> r
    ["Luigi", "Bowser", "Mario"]
    """
    racers[0], racers[-1] = racers[-1], racers[0]


    


