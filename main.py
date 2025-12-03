# 11. Foydalanuvchi to'rtburchakning tomonlarini kiritadi, va agar tomonlar teng bo'lsa "Kvadrat" degan xabarni chiqaring. Aks holda "To'rtburchak" degan xabarni chiqaring.

a = float(input("Birinchi tomonni kiriting: "))
b = float(input("Ikkinchi tomonni kiriting: "))

if a == b:
    print("Kvadrat")
else:
    print("To'rtburchak")
  # 7. Foydalanuvchidan uchta son kiritishni so'rang va eng katta sonni toping.
a = int(input("1-sonni kiriting: "))
b = int(input("2-sonni kiriting: "))
c = int(input("3-sonni kiriting: "))

eng_katta = max(a, b, c)
print("Eng katta son:", eng_katta)
Python# 8. Foydalanuvchidan yil kiritishni so'rang va agar yil kabisa bo'lsa "Kabisa yili" degan xabarni, aks holda "Oddiy yil" degan xabarni chiqaring.

yil = int(input("Yilni kiriting: "))

if (yil % 4 == 0 and yil % 100 != 0) or (yil % 400 == 0):
    print("Kabisa yili")
else:
    print("Oddiy yil")
Python# 9. Foydalanuvchidan uchta son kiritishni so'rang va eng kichik sonni toping.

a = int(input("1-son: "))
b = int(input("2-son: "))
c = int(input("3-son: "))

eng_kichik = min(a, b, c)
print("Eng kichik son:", eng_kichik)
Python# 10. Foydalanuvchidan raqam (0 dan 10 gacha) so'rang.
# Agar raqam 0 ga teng bo'lsa "0" deb,
# 1 ga teng bo'lsa "1" deb,
# aks holda "boshqa raqam" deb chiqaruvchi dastur.

n = int(input("0 dan 10 gacha bo'lgan raqam kiriting: "))

if n == 0:
    print("0")
elif n == 1:
    print("1")
else:
    print("boshqa raqam")
Python# 11. Foydalanuvchi to'rtburchakning tomonlarini kiritadi, va agar tomonlar teng bo'lsa "Kvadrat" degan xabarni chiqaring. Aks holda "To'rtburchak" degan xabarni chiqaring.

a = float(input("Birinchi tomonni kiriting: "))
b = float(input("Ikkinchi tomonni kiriting: "))

if a == b:
    print("Kvadrat")
else:
    print("To'rtburchak")
