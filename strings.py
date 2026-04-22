print('Pluto\'s a planet!')
print("That's \"cool\"")
print("Look, a mountain: /\\")
print("1\n2 3")   # this last format makes python start a new line \n
print ("Hello\nworld ")

triplequoted_hello = """hello
world"""
print(triplequoted_hello)
# triplequoted_hello == hello \

print("hello", end='12')
print("world")

# strings are sequences 
planet = 'Pluto'
print (planet[0])
print (planet[-3:])
size = len(planet)
print (size)
print ([char+'! ' for char in planet])

# we cannot modify strings .
# str.split() and str.join

words = "pluto is a planet"
words2 = words.split()
lastword = '*'.join([words1.upper() for words1 in words2])
print(lastword)

datestr = '1956-01-31'
year, month, day = datestr.split('-')
datestr2 = '/'.join ([month,day,year])
print (datestr2)

couples = "Racheal,BRIAN and MELLISA,NJAGUA"
spliters = couples.split(',')
together = " + ".join([spliter.lower() for spliter in spliters])
print(together)

# str.format()

planet + ', we miss you.'

# if you want to use a non string object first call str() method otherwise it will be an error
position = 9 
phrase2 = planet + ' you\'ll always be the ' + str(position) + "th planent to me "
print (phrase2)
# best method

best_phrase = "{}, you'll always be the {}th planet to me." .format(planet,position)
print(best_phrase)

pluto_mass = 1.303 * 10**22
earth_mass = 5.9722 * 10**24
population = 52910390

weight = "{} weighs about {:.2}kgs ({:.3%} of Earth's mass).it is home to {:,} Plutonians.".format(planet, pluto_mass,pluto_mass / earth_mass, population,)
print(weight) 

s = """PLuto is a {0}
No, it's a {1}.
{0}!
{1}!""".format('planet','dwarf planet')
print(s)


c = """Sometimes when {0} think about {1} 
my head says{2}!
why? because {1} is older and more successful than {0}
moreover it's supposed to be a {2}
because {0} and {1} can never work!
also {0} am supposed to be focusing on my future
which is more important.{1} is a distraction that {0} said {2}""".format('I','Charlie','NO')
print(c)

# Dictionaries
numbers = {'one':1, 'two':2, 'three':3}
numbers['eleven'] = 11
numbers['one'] = 'Pluto'
print (numbers)

planets = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']
planet_to_initial = {planet:planet[0] for planet in planets}
print (planet_to_initial)

# in operator
'Saturn' in planet_to_initial

for k in numbers:
    print("{} = {}".format(k, numbers[k]))

student = {
    "name": "Cristina",
    "age": 19,
    "city": "Lyon"
}
for key in student.keys():
    print(key)
for value in student.values():
    print(value)

# dict.items() .. gives you both key and item values as pairs 
print (student.items())
for key, value in student.items():
    print(key, value)


