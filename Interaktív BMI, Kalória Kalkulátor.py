# Készítette Pajtli Péter.


név = input("Add meg a neved: ")
életkor = int(input("Add meg az életkorod: "))
testsúly = float(input("Add meg a testúlyod kg-ban: "))
magasság = float(input("Add meg a magasságod méterben: "))

bmi = testsúly / (magasság ** 2)
bmr = 10 * testsúly + 6.25 * (magasság * 1.8) -5 * életkor + 5

print(".........Eredmények......... ")
print("Név: ", név)
print("Életkor: ", életkor)
print("Testsúly: ", testsúly, "kg")
print("Magasság: ", magasság, "m")
print("BMI:", round(bmi, 2))
print("Alapanyagcsere (BMR): ", round(bmr), "kcal/nap")