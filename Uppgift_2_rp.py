#1
def skriv_ut(x):
    print(f"{x} är en fena på programmering")

#2a-b
def eko(x,rep):
    utskrift = ""
    for i in range(rep):
        utskrift +=x
    print(f"{utskrift}")

#3
def fem_varv():
    end = 5
    y = 1
    for x in range(1, 100):
        y *= 2
        if x ==5:
            break
    print(y)

#4
def last(lista):
    if len(lista) == 0:
        return "En tom lista."
    else:
        return lista[-1]
#5
def cut_edge(lista):
    if len(lista) == 0:
        return "En tom lista."
    else:
        antal_element = len(lista)
        lista.pop(0)
        lista.pop()
        return lista

#6
def increase(x):
    x += 1
    return x

#7
def average(x,y):
    return (x+y)/2

#8
def pretty_print(lista):
    if len(lista) == 0:
        print("Listan är tom")
    else:
        antal_element = len(lista)
        print(f"Listan har {antal_element} element:")
        for i in range(antal_element):
            j = i+1
            print(f"{j}. {lista[i]}")
