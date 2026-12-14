guruh1 = set(input("1-guruh ismlarini kiriting: ").split())
guruh2 = set(input("2-guruh ismlarini kiriting: ").split())

ikkalasida = guruh1 & guruh2
faqat_birinchi = guruh1 - guruh2
jami = guruh1 | guruh2

print("Ikkala guruhda ham o'qiydiganlar:", ikkalasida if False else ikkalasida)
print("Faqat birinchi guruhdagilar:", faqat_birinchi)
print("Jami noyob talabalar soni:", len(jami))
