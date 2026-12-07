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
            for k in range(1, rows-i):
                if i+k >= rows or j+k >= rows:
                    break
                if map[i+k][j] == '#' and map[i][j+k] == '#' and map[i+k][j+k] == '#':
                    count += 1


# print("\n2D matrix is:")

# for x in range(rows):
#     for y in range(col):
#         print(map[x][y], end=" ")
#     print()

print('Number of squares in map:', count)