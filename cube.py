cube = [[1]*3, [1]*3, [1]*3, [2]*3, [2]*3, [2]*3, [3]*3, [3]*3, [3]*3, [4]*3, [4]*3, [4]*3, [5]*3, [5]*3, [5]*3, [6]*3, [6]*3, [6]*3]
colors = ["G", "O", "B", "R", "Y", "W"]

# 1 = Green 
# 2 = Orange 
# 3 = Blue 
# 4 = Red 
# 5 = Yellow 
# 6 = White 

### CHANGE TO UNFOLDED VIEW
counter = 0
for i in range(len(cube)): 
    if i % 3 == 0:
        print(colors[counter] + " Side")
        counter += 1
    print(cube[i])

print("Algorithm (put spaces in between): ")
algorithm = input("").lower().split()

for i in algorithm: 
    # U moves
    if i == "u": 
        print("u")
    elif i == "u'": 
        print("u'")
    elif i == "u2": 
        print("u2")

    # D moves
    elif i == "d": 
        print("d")
    elif i == "d'": 
        print("d'")
    elif i == "d2": 
        print("d2")

    # F moves
    elif i == "f": 
        print("f")
    elif i == "f'": 
        print("f'")
    elif i == "f2": 
        print("f2")

    # B moves
    elif i == "b": 
        print("b")
    elif i == "b'": 
        print("b'")
    elif i == "b2": 
        print("b2")

    # R moves
    elif i == "r": 
        print("r")
    elif i == "r'": 
        print("r'")
    elif i == "r2": 
        print("r2")
    
    # L moves
    elif i == "l": 
        print("l")
    elif i == "l'": 
        print("l'")
    elif i == "l2": 
        print("l2")

    else:
        print("There was a typo. Try again.")