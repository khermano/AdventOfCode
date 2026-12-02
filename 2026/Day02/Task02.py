# waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

n = 0
prevPosition = 0
r_number = 0
o_number = 0
y_number = 0
g_number = 0
b_number = 0
v_number = 0
file = open('program.txt', 'r', encoding="utf-8")
while 1:
    char = file.read(1)         
    if not char:
        print('End of file.')
        break
    match char:
        case 'r':
            r_number = r_number + 1
        case 'o':
            o_number = o_number + 1
        case 'y':
            y_number = y_number + 1
        case 'g':
            g_number = g_number + 1
        case 'b':
            b_number = b_number + 1
        case 'v':
            v_number = v_number + 1
        case _:
            print('Invalid input! Must be \'r\', \'o\', \'y\', \'g\', \'b\' or \'v\'')
            break
file.close()

n = r_number*6
print('r_number=', r_number, 'n=', n)
if v_number > 0:
    n = n + 5 + (v_number-1)*6
    prevPosition = 5
    print('v_number=', v_number, 'n=', n)
if b_number > 0:
    if prevPosition < 4:
        n = n + (4-prevPosition) + (b_number-1)*6
    else:
        n = n + (6-prevPosition+4) + (b_number-1)*6
    prevPosition = 4
    print('b_number=', b_number, 'n=', n)
if g_number > 0:
    if prevPosition < 3:
        n = n + (3-prevPosition) + (g_number-1)*6
    else:
        n = n + (6-prevPosition+3) + (g_number-1)*6
    prevPosition = 3
    print('g_number=', g_number, 'n=', n)    
if y_number > 0:
    if prevPosition < 2:
        n = n + (2-prevPosition) + (y_number-1)*6
    else:
        n = n + (6-prevPosition+2) + (y_number-1)*6
    prevPosition = 2
    print('y_number=', y_number, 'n=', n)
if o_number > 0:
    n = n + (6-prevPosition+1) + (o_number-1)*6
    prevPosition = 1
    print('o_number=', o_number, 'n=', n)

print('Distance is ', n)