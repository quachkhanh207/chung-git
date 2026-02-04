def diem_tb(a, b, c):
    return (a + b + c) / 3

a = float(input("Nhập điểm 1: "))
b = float(input("Nhập điểm 2: "))
c = float(input("Nhập điểm 3: "))

diem = diem_tb(a, b, c)

if diem >= 8:
    print("giỏi")
elif diem >= 6.5:
    print("khá")
elif diem >= 5:
    print("bình thường")
else:
    print("yếu")
