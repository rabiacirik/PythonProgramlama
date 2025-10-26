kilo = float(input("Lütfen kilonuzu kg cinsinden giriniz: "))
boy = float(input("Lütfen boyunuzu giriniz: "))

if boy>3:
    boy=boy/100

BKI = kilo/(boy*boy)

print("Vücut Kitle İndeksiniz: ", BKI)

if BKI<18.5:
    print("Zayıf")

elif 18.5<=BKI<24.9:
    print("Normal kilolu")

elif 25<=BKI<29.9:
    print("Fazla kilolu")

elif BKI>=30:
    print("obez")    

kiloAltSınır = 18.5*(boy*boy)
kiloÜstSınır = 24.9*(boy*boy)
print("Normal kilo aralığınız: ", kiloAltSınır,"-", kiloÜstSınır)
