nilai = list(map(int, input().split()))
nilai.sort()
rata_rata = sum(nilai) / len(nilai)

print("Nilai urut :", nilai)
print("Tertinggi :", nilai[-1])
print("Terendah :", nilai[0])
print(f"Rata-rata : {rata_rata:.2f}")
