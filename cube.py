# v1 unfinished
# revise with numpy
# review stack overflow rotation math 
# rotate lists: https://www.askpython.com/python/examples/rotate-lists-in-python
# add options to rotate (x, y, z) and possibly slice moves? 
# split into FUNCTIONS

import copy

cube = [
    [["🟩"]*3, ["🟩"]*3, ["🟩"]*3], 
    [["🟧"]*3, ["🟧"]*3, ["🟧"]*3], 
    [["🟦"]*3, ["🟦"]*3, ["🟦"]*3],
    [["🟥"]*3, ["🟥"]*3, ["🟥"]*3],
    [["🟨"]*3, ["🟨"]*3, ["🟨"]*3], 
    [["⬜"]*3, ["⬜"]*3, ["⬜"]*3]]

colors = ["G", "O", "B", "R", "Y", "W"]

# 0 = Green 🟩
# 1 = Orange 🟧
# 2 = Blue 🟦
# 3 = Red 🟥
# 4 = Yellow 🟨
# 5 = White ⬜

def draw(cube): 
    print(f"""
                          {cube[4][0][0]} {cube[4][0][1]} {cube[4][0][2]}
                          {cube[4][1][0]} {cube[4][1][1]} {cube[4][1][2]}
                          {cube[4][2][0]} {cube[4][2][1]} {cube[4][2][2]}
                          --------
    {cube[0][0][0]} {cube[0][0][1]} {cube[0][0][2]} | {cube[1][0][0]} {cube[1][0][1]} {cube[1][0][2]} | {cube[2][0][0]} {cube[2][0][1]} {cube[2][0][2]} | {cube[3][0][0]} {cube[3][0][1]} {cube[3][0][2]}
    {cube[0][1][0]} {cube[0][1][1]} {cube[0][1][2]} | {cube[1][1][0]} {cube[1][1][1]} {cube[1][1][2]} | {cube[2][1][0]} {cube[2][1][1]} {cube[2][1][2]} | {cube[3][1][0]} {cube[3][1][1]} {cube[3][1][2]}
    {cube[0][2][0]} {cube[0][2][1]} {cube[0][2][2]} | {cube[1][2][0]} {cube[1][2][1]} {cube[1][2][2]} | {cube[2][2][0]} {cube[2][2][1]} {cube[2][2][2]} | {cube[3][2][0]} {cube[3][2][1]} {cube[3][2][2]}
                          --------
                          {cube[5][0][0]} {cube[5][0][1]} {cube[5][0][2]}
                          {cube[5][1][0]} {cube[5][1][1]} {cube[5][1][2]}
                          {cube[5][2][0]} {cube[5][2][1]} {cube[5][2][2]}
    """)


print("Algorithm (put spaces in between): ")
algorithm = input("").lower().split()

for i in algorithm: 
    translation = ""
    rotation = ""

    current_state = copy.deepcopy(cube)

    if "u" in i:
        translation = 0
        rotation = 4
    if "d" in i: 
        translation = 2 
        rotation = 5

    # U and D moves
    if i == "u" or i == "d'": 
        for face in range(4): 
            if face == 3: 
                cube[face][translation] = current_state[0][translation]
                break
            else: 
                cube[face][translation] = cube[face+1][translation]

        # https://stackoverflow.com/questions/53895650/matrix-90-degree-clockwise-rotation-using-list-in-python
        cube[rotation] = [list(reversed(col)) for col in zip(*current_state[rotation])]
    
    elif i == "u'" or i == "d": 
        for face in range(3, -1, -1): 
            if face == 0: 
                cube[face][translation] = current_state[3][translation]
                break 
            else: 
                cube[face][translation] = cube[face-1][translation]

        # https://stackoverflow.com/questions/53250821/in-python-how-do-i-rotate-a-matrix-90-degrees-counterclockwise
        cube[rotation] = [[current_state[rotation][j][i] for j in range(len(current_state[rotation]))] for i in range(len(current_state[rotation][0])-1,-1,-1)]

    elif i == "u2" or i == "d2": 
        cube[0][translation], cube[2][translation] = cube[2][translation], cube[0][translation]
        cube[1][translation], cube[3][translation] = cube[3][translation], cube[1][translation]

        cube[rotation] = [row[::-1] for row in current_state[rotation][::-1]]

    # F moves
    elif i == "f": 
        for k in range(3):
            j = 2 - k
            cube[4][2][j] = current_state[1][k][2]
            cube[3][j][0] = current_state[4][2][j]
            cube[5][0][k] = current_state[3][j][0]
            cube[1][k][2] = current_state[5][0][k] 
        
        cube[2] = [list(reversed(col)) for col in zip(*current_state[2])]
    
    elif i == "f'": 
        for k in range(3): 
            j = 2 - k
            cube[4][2][j] = current_state[3][j][0]
            cube[3][j][0] = current_state[5][0][k] 
            cube[5][0][k] = current_state[1][k][2]
            cube[1][k][2] = current_state[4][2][j]

        cube[2] = [[current_state[2][j][i] for j in range(len(current_state[2]))] for i in range(len(current_state[2][0])-1,-1,-1)]

    elif i == "f2": 
        for k in range(3): 
            j = 2 - k
            cube[4][2][j], cube[5][0][k] = cube[5][0][k], cube[4][2][j]
            cube[1][k][2], cube[3][j][0] = cube[3][j][0], cube[1][k][2]

        cube[2] = [row[::-1] for row in current_state[2][::-1]]

#     # B moves
    elif i == "b": 
        print("b")
    elif i == "b'": 
        print("b'")
    elif i == "b2": 
        print("b2")

#     # R moves
#     elif i == "r": 
#         print("r")
#     elif i == "r'": 
#         print("r'")
#     elif i == "r2": 
#         print("r2")
    
#     # L moves
#     elif i == "l": 
#         print("l")
#     elif i == "l'": 
#         print("l'")
#     elif i == "l2": 
#         print("l2")

#     else:
#         print("There was a typo. Try again.")
#         break 

draw(cube)