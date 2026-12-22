belanja = input().split(", ")
baru = input()
dibeli = input()

belanja.append(baru)
if dibeli in belanja:
    belanja.remove(dibeli)
else:
    print(dibeli, "tidak ada di daftar")

print("Daftar belanja :", belanja)
print("Jumlah barang :", len(belanja))
