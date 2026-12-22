n = int(input())
stok = {}
for i in range(n):
    nama, jumlah = input().rsplit(maxsplit=1)
    stok[nama] = int(jumlah)

m = int(input())
for i in range(m):
    nama, jumlah = input().rsplit(maxsplit=1)
    jual = int(jumlah)
    if nama not in stok:
        print(f"Barang {nama} tidak ada")
    elif stok[nama] < jual:
        print(f"Stok {nama} tidak cukup")
    else:
        stok[nama] -= jual
        print(f"Terjual {nama} {jual}, sisa {stok[nama]}")

print("Stok akhir :", stok)
