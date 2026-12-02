puzzleInput = []
i = 0
with open("puzzleInput.txt", "r", encoding="utf-8") as file:
    for line in file:
        number = int(line)
        puzzleInput.append(number)

first = -1
numberOfFirst = 0
second = -1
numberOfSecond = 0
third = -1
numberOfThird = 0


puzzleInput.sort(reverse=True)

first = puzzleInput[0]
numberOfFirst = puzzleInput.count(first)
i = numberOfFirst

while i < len(puzzleInput):
    nextCount = puzzleInput.count(puzzleInput[i])
    if nextCount > numberOfFirst:
        numberOfThird = numberOfSecond
        third = second
        numberOfSecond = numberOfFirst
        second = first
        numberOfFirst = nextCount
        first = puzzleInput[i]
    elif nextCount > numberOfSecond:
        numberOfThird = numberOfSecond
        third = second
        numberOfSecond = nextCount
        second = puzzleInput[i]
    elif nextCount > numberOfThird:
        numberOfThird = nextCount
        third = puzzleInput[i]
    i = i + nextCount

print('First:', first, ', second: ', second, ', third: ', third)

# Correct is "First: 746 , second:  898 , third:  409"