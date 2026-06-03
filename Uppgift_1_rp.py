#1a Parameter t används inte.
def foo(t):
    print("test")
foo("hej")

#1b print anropar inte fun1, därav print skriver ut det som står mellan parenteser.
def fun1(x, y):
    return x * y
print(3, 5)

#1c Anropar fun1 med argument 3 och 5, returnerar 15 tillbaka till print
def fun1(x, y):
    return x * y
print(fun1(3, 5))

#1d
# Skickar en 2a och returnerar 10
# Skickar sedan en 3a och returnerar 15
# Lägger ihop 10+15. Summan multiplicerar med 5 vilket blir 125.
def fun2(i):
    return 5 * i
x = 2
y = 3
a = fun2(fun2(x) + fun2(y))
print(a)

#1e
a = 5
def fun3(a):
   a += 1
a += 2 # 5+2 = 7
print(a) #Skriver ut 7 eftersom fun3 anropas ej.

#1f
#Anropar goo med argument foo och 3
#Parameter x är således en funktion.
#Vid retur i goo anropas foo(3),eftersom x är foo.
#foo med inparameter 3 returnerar 18.
#18 skrivs ut i terminalen.
def foo(i):
    return 2*i*i

def goo(x, y):
    return x(y)

a = goo(foo, 3);
print(a)

#1g
#is_number returnerar true när inparameter är int eller float.
def is_number(x):
    if isinstance(x, int):
        return True
    elif isinstance(x, float):
        return True
    return False
print(is_number(5.2))
print(is_number(42.2))

#Alt1
def is_number(x):
    if isinstance(x, int) or isinstance(x, float):
        return True
    else:
        return False
print(is_number(5.2))
print(is_number(42.2))

#Alt2
def is_number(x):
    return isinstance(x, int) or isinstance(x, float)
print(is_number(2))
print(is_number(42.2))

#Alt3
x = 2
print(isinstance(x, int) or isinstance(x, float))

#1h
def average_words(strings):
    found = []
    for item in strings:
        if 4 < len(item) < 8:
            found.append(item)
    return found

average_words(["sup", "how's", "it", "going", "reflecting", "on",
"programs", "and", "coding"])


#1g:
#Skicka listor till funktionen "find_min" och returnerar minsta värde i listan
#-11
#inget värde
# 0

def find_min(numbers):
    counter = 0
    if len(numbers) < 1: #Hanterar en tom lista
        return print("No item found in the list")
    else:
        for item in numbers:
            if item < counter:
                counter = item
        print(f"The smallest item is: {counter}")
        return counter
find_min([10, 3, -4, -11])
find_min([])
find_min([100])