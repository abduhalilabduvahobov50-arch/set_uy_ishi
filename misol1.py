n = int(input("Nechta son kiritasiz: "))

s = []

for i in range(n):
    son = int(input(f"{i + 1}-sonni kiriting: "))
    s.append(son)

if len(s) != len(set(s)):
    print("Takrorlanuvchi sonlar mavjud:")

    takrorlangan = set()

    for son in s:
        if s.count(son) > 1:
            takrorlangan.add(son)

    print(takrorlangan)
else:
    print("Takrorlanuvchi sonlar yo'q.")
