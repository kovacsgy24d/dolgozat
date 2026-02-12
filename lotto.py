fajl = open("lotto.txt", "r")
sorok = fajl.readlines()
fajl.close()

hetek_szama = len(sorok)

print("Ennyi hét sorsolás van:", hetek_szama)


print("Hetek száma:", len(sorok))


print("\nNyerőszámok:")
osszes = []

for sor in sorok:
    print(sor.strip())
    szamok = sor.strip().split()
    for szam in szamok:
        osszes.append(int(szam))


legtobb = 0
legszam = 0

for szam in osszes:
    db = osszes.count(szam)
    if db > legtobb:
        legtobb = db
        legszam = szam

print("\nLeggyakoribb szám:", legszam)


tipp = []
print("\nAdj meg 5 számot:")

for i in range(5):
    szam = int(input("Szám: "))
    tipp.append(szam)

utolso = sorok[-1].strip().split()

talalat = 0
for szam in tipp:
    if str(szam) in utolso:
        talalat += 1

print("Találatok:", talalat)


tuti = []

while len(tuti) < 5:
    maxdb = 0
    maxszam = 0
    for szam in osszes:
        if szam not in tuti:
            db = osszes.count(szam)
            if db > maxdb:
                maxdb = db
                maxszam = szam
    tuti.append(maxszam)

f = open("tipp.txt", "w")
for szam in tuti:
    f.write(str(szam) + " ")
f.close()