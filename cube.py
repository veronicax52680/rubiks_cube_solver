# v1 unfinished
# revise with numpy
# can look at it as corner, edge pieces? 
# review stack overflow rotation math 
# rotate lists: https://www.askpython.com/python/examples/rotate-lists-in-python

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
    {cube[0][2][0]} {cube[0][2][1]} {cube[0][2][1]} | {cube[1][2][0]} {cube[1][2][1]} {cube[1][2][2]} | {cube[2][2][0]} {cube[2][2][1]} {cube[2][2][2]} | {cube[3][2][0]} {cube[3][2][1]} {cube[3][2][2]}
                          --------
                          {cube[5][0][0]} {cube[5][0][1]} {cube[5][0][2]}
                          {cube[5][1][0]} {cube[5][1][1]} {cube[5][1][2]}
                          {cube[5][2][0]} {cube[5][2][1]} {cube[5][2][2]}
    """)


print("Algorithm (put spaces in between): ")
algorithm = input("").lower().split()

for i in algorithm: 
    # U moves
    if i == "u": 
        first = cube[0][0]
        for face in range(4): 
            if face == 3: 
                cube[face][0] = first
                break
            else: 
                cube[face][0] = cube[face+1][0]
        # https://stackoverflow.com/questions/53895650/matrix-90-degree-clockwise-rotation-using-list-in-python
        matrix = cube[4]
        cube[4] = [list(reversed(col)) for col in zip(*matrix)]
    
    elif i == "u'": 
        first = cube[3][0]
        for face in range(3, -1, -1): 
            if face == 0: 
                cube[face][0] = first
                break 
            else: 
                cube[face][0] = cube[face-1][0]

        # https://stackoverflow.com/questions/53250821/in-python-how-do-i-rotate-a-matrix-90-degrees-counterclockwise
        matrix = cube[4]
        cube[4] = [[matrix[j][i] for j in range(len(matrix))] for i in range(len(matrix[0])-1,-1,-1)]

    elif i == "u2": 
        cube[0][0], cube[2][0] = cube[2][0], cube[0][2]
        cube[1][0], cube[3][0] = cube[3][0], cube[1][0]
        matrix = cube[4]
        cube[4] = [row[::-1] for row in matrix[::-1]]

#     # D moves
#     elif i == "d":
#         print("d")
#     elif i == "d'": 
#         print("d'")
#     elif i == "d2": 
#         print("d2")

    # F moves
    elif i == "f": 
        # 1 and 3 need to change columns 
        # surrounding = (1, 3, 4, 5)
        # first = cube[surrounding[2]][0]
        # for face in surrounding: 
        #     if face == 3: 
        #         cube[face][0] = first
        #         break
        #     else: 
        #         cube[face][0] = cube[face+1][0]
        
        matrix = cube[2]
        cube[2] = [list(reversed(col)) for col in zip(*matrix)]
    # elif i == "f'": 
    #     print("f'")
    # elif i == "f2": 
    #     print("f2")

#     # B moves
#     elif i == "b": 
#         print("b")
#     elif i == "b'": 
#         print("b'")
#     elif i == "b2": 
#         print("b2")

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