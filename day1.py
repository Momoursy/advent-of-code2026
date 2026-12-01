from collections import Counter

getallen = open("input.txt").read().split()
telling = Counter(getallen)

deel1 = 1
for getal, aantal in telling.most_common(3):
    deel1 = deel1 * int(getal)
print("Deel 1:", deel1)

deel2 = 1
for getal, aantal in telling.most_common()[-3:]:
    deel2 = deel2 * int(getal)
print("Deel 2:", deel2)
