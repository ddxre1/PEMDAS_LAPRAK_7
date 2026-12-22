n = int(input())
stok = {}

for i in range(n):
    nama, jumlah = input().rsplit(maxsplit=1)
    stok[nama] = int(jumlah)

cari = input()
for nama, jumlah in stok.items():
    print(f"{nama} : {jumlah}")

if cari in stok:
    print(f"Stok {cari} saat ini : {stok[cari]}")
else:
    print(f"Barang {cari} tidak ada di gudang")
