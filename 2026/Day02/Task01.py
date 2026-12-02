# waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
n = 0
prevCharPosition = 0

# def addDistance(prevCharPosition, position, n):
#     if prevCharPosition == position:
#         n = n + 6   
#     elif prevCharPosition < position:
#         n = n + (position - prevCharPosition)
#         prevCharPosition = position
#     else:
#         n = n + (6 - prevCharPosition) + position
#         prevCharPosition = position
#     return n

file = open('program.txt', 'r', encoding="utf-8")
while 1:
    char = file.read(1)         
    if not char:
        print('End of file.')
        break
    match char:
        case 'r':
            if prevCharPosition == 0:
                n = n + 6   
            elif prevCharPosition < 0:
                prevCharPosition = 0
            else:
                n = n + (6 - prevCharPosition)
                prevCharPosition = 0
            # n = addDistance(prevCharPosition, 1, n)
        case 'o':
            if prevCharPosition == 1:
                n = n + 6   
            elif prevCharPosition < 1:
                n = n + 1
                prevCharPosition = 1
            else:
                n = n + (6 - prevCharPosition) + 1
                prevCharPosition = 1
            # n = addDistance(prevCharPosition, 1, n)
            print('o, distance = ', n)
        case 'y':
            if prevCharPosition == 2:
                n = n + 6   
            elif prevCharPosition < 2:
                n = n + (2 - prevCharPosition)
                prevCharPosition = 2
            else:
                n = n + (6 - prevCharPosition) + 2
                prevCharPosition = 2
            # n = addDistance(prevCharPosition, 2, n)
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
            # n = addDistance(prevCharPosition, 3, n)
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
            # n = addDistance(prevCharPosition, 4, n)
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
            # n = addDistance(prevCharPosition, 5, n)
            print('v, distance = ', n)
        case _:
            print('Invalid input! Must be \'r\', \'o\', \'y\', \'g\', \'b\' or \'v\'')
            break
print('Distance is ', n)
file.close()