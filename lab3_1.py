a=float(input("Nhập số tiền đơn hàng: "))
def thanh_toan(a, b):
    if a >= 1000:
        b=a*0.1
    else:
        a=a
        return a,b
tien, tra=thanh_toan(a)
print("số tiền ban đầu ", tien)
print("số tiền phải trả ", tra)