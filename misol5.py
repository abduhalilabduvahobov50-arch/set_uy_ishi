sonlar = [3, 1, 3, 2, 1, 2]

natija = []
tekshirilgan = set()

for son in sonlar:
    if son not in tekshirilgan:
        natija.append(son)
        tekshirilgan.add(son)

print("Asl ro'yxat:", sonlar)
print("Takroriy elementlarsiz:", natija)