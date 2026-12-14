
gap1 = input("Birinchi gapni kiriting: ").lower()
gap2 = input("Ikkinchi gapni kiriting: ").lower()

sozlar1 = set(gap1.split())
sozlar2 = set(gap2.split())

natija = sozlar1 ^ sozlar2

print("Faqat bitta gapda uchraydigan so'zlar:")
print(sorted(natija))
