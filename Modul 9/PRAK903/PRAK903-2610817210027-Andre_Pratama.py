n = int(input())
tujuan = []

for i in range(n):
    nama, lintang, bujur = input().rsplit(maxsplit=2)
    kota = (nama, float(lintang), float(bujur))
    tujuan.append(kota)

for nama, lintang, bujur in tujuan:
    print(f"{nama} : lintang {lintang}, bujur {bujur}")

print("Tujuan pertama :", tujuan[0])
