duree = int(input("duree en secondes :"))
heures = duree // 3600
rest = duree % 3600
minutes = rest //60
second = rest %60
print(f"{heures}h {minutes:02d} min {second:02d} s ")