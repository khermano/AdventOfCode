map = []
rows = 0
count = 0
file = open('puzzleInputMapOfTrees.txt', 'r', encoding="utf-8")
while 1:
    line = file.readline()
    if not line:
        # print('End of file.')
        break
    map.append(line)
    rows += 1
file.close()

for i in range(rows):
    for j in range(rows):
        if map[i][j] == '#':
            for k in range(1, rows):
                if i+k >= rows or j+k >= rows:
                    break
                if map[i+k][j] == '#' and map[i][j+k] == '#' and map[i+k][j+k] == '#':
                    # print('1. Found on position [',i,',',j,'], [',i+k,',',j,'],[',i,',',j+k,'], [',i+k,',',j+k,'] with k=',k)
                    count += 1
            for a in range(1,rows):
                for b in range(1,rows):       
                    if i+a < rows and j+b < rows and i+b < rows and j-a >= 0 and i+a+b < rows and j+b-a >=0:
                        if map[i+a][j+b] == '#' and map[i+b][j-a] == '#' and map[i+a+b][j+b-a] == '#':
                            # print('2. Found on position [',i,',',j,'], [',i+a,',',j+b,'],[',i+b,',',j-a,'], [',i+a+b,',',j+b-a,'],a=',a,',b=',b)
                            count += 1
                

# print("\n2D matrix is:")

# for x in range(rows):
#     for y in range(rows):
#         print(map[x][y], end=" ")
#     print()

print('Number of squares in map:', count)