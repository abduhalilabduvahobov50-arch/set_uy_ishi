gap = input("Gap kiriting: ").lower()

unlilar = {'a', 'e', 'i', 'o', 'u'}

ishlatilgan = set(gap) & unlilar
ishlatilmagan = unlilar - ishlatilgan

print("Har xil unli harflar soni:", len(ishlatilgan))
print("Ishlatilgan unlilar:", ishlatilgan)
print("Ishlatilmagan unlilar:", ishlatilmagan)