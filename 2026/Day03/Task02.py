map = []
rows = 0
count = 0
file = open('exampleMap.txt', 'r', encoding="utf-8")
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
                    print('1. Found on position',i,',',j,' with k=',k)
                    count += 1
                if map[j][j+k] == '#' and map[i+k][i] == '#' and map[j+k][i+k] == '#':
                    if i < j:
                        print('2. Found on position',i,',',j,' with k=',k)
                        count += 1
                if i+k+2*k <= rows and j+2*k <= rows and i < j:
                    if map[i+k][j+2*k] == '#' and map[j][i+k] == '#' and map[i+k+2*k][j+k] == '#':
                        print('3. Found on position',i,',',j,' with k=',k)
                        count += 1

# [0,2]
# [1,4]
# [2,1] [2,6]
# [3,3] 
# [4,0] [4,5]
# [5,2] 
# [6,4]

# [0,2] [1,4]
# [2,1] [3,3] 

# [0,4] [2,0]
# [4,6] [6,2]

# 0,1 1,4
# 3,0 4,3

# 0,0 0,3 0,6
# 3,0 3,3 3,6
# 6,0 6,3 6,6

print("\n2D matrix is:")

for x in range(rows):
    for y in range(rows):
        print(map[x][y], end=" ")
    print()

print('Number of squares in map:', count)