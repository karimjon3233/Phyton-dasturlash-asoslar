#mevalar = ['olma', 'anjir','shaftoli', "o'rik"]
#narxlar = [12000, 18000, 10900, 22000, 25000, 36000, -25, 63.2]
#narxlar_2 = [3000, 2500066, 65464654, 51654165415]

#sonlar = ['bir', 'ikki', 3, 4, 5]

#print("Birinchi meve:", mevalar[0])
#print("Ikkinchi meve:", mevalar[1])

#print("Birinchi meve:", mevalar[0].title())
#print("Ikkinchi meve:", mevalar[1].upper())
#print(narxlar+narxlar_2)


mevalar = ['olma', 'anjir','shaftoli', "o'rik"]
mevalar.sort()  #ro'yxatni saralaydi
print(mevalar)

cars = []
cars.append('LASETTI')
cars.append('NEXIA 3')
cars.append('COBALT')
del cars[0]
print(cars)

bozorlik = ["yog", 'un', 'piyoz', 'banan', 'gosht']
maxsulot = bozorlik.pop(3)
bozorlik.remove('yog')
print(maxsulot)
print(bozorlik) 

narxlar = [12000, 18000, 10900, 22000, 25000, 36000, -25, 63.2]
yigindi = narxlar[0]+20000
print(yigindi)
print(narxlar)


















