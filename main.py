from random import *
import os
from tokenize import endpats

field = []
mines = []
def dig(x, y):
    if 0 <= x <  len(field[0]) and 0 <= y <  len(field):
        if field[y][x] != "?":
            return
        field[y][x] = 0
        try:
            field[y][x] += (mines[y - 1][x] == "1") * (y > 0)
        except:
            pass
        try:
            field[y][x] +=  (mines[y + 1][x] == "1") * (y < len(mines)-1)
        except:
            pass
        try:
            field[y][x] += (mines[y][x - 1] == "1") * (x > 0)
        except:
            pass
        try:
            field[y][x] +=  (mines[y][x + 1] == "1") * (x < len(mines[0]) - 1)
        except:
            pass
        try:
            field[y][x] += (mines[y - 1][x - 1] == "1") * (x > 0) * (y > 0)
        except:
            pass
        try:
            field[y][x] += (mines[y - 1][x + 1] == "1") * (x < len(mines[0]) - 1) * (y > 0)
        except:
            pass
        try:
            field[y][x] += (mines[y + 1][x - 1] == "1") * (y < len(mines)-1) * (x > 0)
        except:
            pass
        try:
            field[y][x] += (mines[y + 1][x + 1] == "1") * (y < len(mines)-1) * (x < len(mines[0]) - 1)
        except:
            pass
        field[y][x] = str(field[y][x])
    else:
        return

    if field[y][x] == "0":
        dig(x-1,y)
        dig(x-1,y-1)
        dig(x, y-1)
        dig(x+1, y)
        dig(x, y+1)
        dig(x+1, y+1)
        dig(x-1, y+1)
        dig(x+1, y-1)

saves_dir = "saves"
while True:
    command = input()
    if command[:3] == "new":
        w, h = int(command.split()[1]), int(command.split()[2])
        n = randint(int(min(w, h) * 0.9), int(max(w, h)*1.1))
        for i in range(h):
            field.append(["?"] * w)
            mines.append(["0"] * w)
        for i in range(n):
            x,y = randint(0, w-1), randint(0, h-1)
            mines[y][x] = "1"
    elif command[:4] == "save":
        name = command.split()[1]
        try:
            os.mkdir(saves_dir + "/" + name)
            with open(saves_dir + "/" + name + "/" + "field.txt", "w") as f:
                for i in field:
                    f.write(" ".join(i) + "\n")
            with open(saves_dir + "/" + name + "/" + "mines.txt", "w") as f:
                for i in mines:
                    f.write(" ".join(i) + "\n")
        except:
            print("Game with this name already exists")

        print("Game saved")
    elif command[:4] == "open":
        if len(command) == 4:
            print(*os.listdir(saves_dir))
            continue
        name = command.split()[1]
        with open(saves_dir + "/" + name + "/" + "mines.txt", "r") as f:
            mines = []
            for row in f.read().splitlines():
                mines.append(row.split())
        with open(saves_dir + "/" + name + "/" + "field.txt", "r") as f:
            field = []
            for row in f.read().splitlines():
                field.append(row.split())

    elif command[:3] == "del":
        pass
    elif command[:1] == "d":
        x,y = int(command.split()[1]), int(command.split()[2])
        if mines[y][x] == "1":
            print("Game Over")
            for i in range(len(mines)):
                print(*mines[i])
            break
        dig(x,y)
    elif command[:1] == "f":
        x,y = int(command.split()[1]), int(command.split()[2])
        if field[y][x] == "F":
            field[y][x] = "?"
        else:
            field[y][x] = "F"
    else:
        print("Invalid command")

    flag = True
    for i in range(len(mines)):
        for j in range(len(mines[i])):
            if mines[i][j] == "1" and field[i][j] != "F" or field[i][j] == "F" and mines[i][j] == "0":
                print("  ", end="")
                for i in range(len(field[0])):
                    print(i, end=" ")
                print("")
                for i in range(len(field)):
                    print(i, end=" ")
                    print(*field[i])
                flag = False
                break
        if not flag:
            break
    if flag:
        print("You won!")
        print("mines:")
        for i in range(len(mines)):
            print(*mines[i])
        break