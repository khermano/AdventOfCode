# waypoints = ['r', 'o', 'y', 'g', 'b', 'v']\
n = 0
prevCharPosition = 0

file = open('program.txt', 'r', encoding="utf-8")
while 1:
    char = file.read(1)         
    if not char:
        print('End of file.')
        break
    match char:
        case 'r':
            if prevCharPosition == 0:
                n += 6   
            elif prevCharPosition < 0:
                prevCharPosition = 0
            else:
                n += (6 - prevCharPosition)
                prevCharPosition = 0
        case 'o':
            if prevCharPosition == 1:
                n += 6   
            elif prevCharPosition < 1:
                n += 1
                prevCharPosition = 1
            else:
                n += (6 - prevCharPosition) + 1
                prevCharPosition = 1
            print('o, distance = ', n)
        case 'y':
            if prevCharPosition == 2:
                n += 6   
            elif prevCharPosition < 2:
                n += (2 - prevCharPosition)
                prevCharPosition = 2
            else:
                n += (6 - prevCharPosition) + 2
                prevCharPosition = 2
            print('y, distance = ', n)
        case 'g':
            if prevCharPosition == 3:
                n = n + 6   
            elif prevCharPosition < 3:
                n = n + (3 - prevCharPosition)
                prevCharPosition = 3
            else:
                n = n + (6 - prevCharPosition) + 3
                prevCharPosition = 3
            print('g, distance = ', n)
        case 'b':
            if prevCharPosition == 4:
                n = n + 6   
            elif prevCharPosition < 4:
                n = n + (4 - prevCharPosition)
                prevCharPosition = 4
            else:
                n = n + (6 - prevCharPosition) + 4
                prevCharPosition = 4
            print('b, distance = ', n)
        case 'v':
            if prevCharPosition == 5:
                n = n + 6   
            elif prevCharPosition < 5:
                n = n + (5 - prevCharPosition)
                prevCharPosition = 5
            else:
                n = n + (6 - prevCharPosition) + 5
                prevCharPosition = 5
            print('v, distance = ', n)
        case _:
            print('Invalid input! Must be \'r\', \'o\', \'y\', \'g\', \'b\' or \'v\'')
            break
print('Distance is ', n)
file.close()