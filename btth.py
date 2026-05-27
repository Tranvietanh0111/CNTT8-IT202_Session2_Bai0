# nhap cac thong tin co ban cua ca kham
ten_bn = input("nhap ten benh nhan: ")
nam_sinh = int(input("nhap nam sinh: "))
so_ngay_benh = int(input("nhap so ngay bi benh: "))
nhiet_do = float(input("nhap nhiet do co the: "))
gia_goc = float(input("nhap chi phi kham: "))

# in ra thong tin vua nhap
thong_tin = f"""
ket qua
ten: {ten_bn}
nam sinh: {nam_sinh} 
so ngay bi benh: {so_ngay_benh}
nhiet do co the: {nhiet_do}
"""
print(thong_tin)

# kiem tra tinh hop le cua du lieu dau vao
if ten_bn == "":
    print("ten khong duoc de trong!")
if nam_sinh < 1900 or nam_sinh > 2026:
    print("nam sinh khong hop le!") 
if so_ngay_benh < 0:
    print("so ngay bi benh khong hop le!") 
if nhiet_do < 30 or nhiet_do > 45:
    print("nhiet do co the khong hop le!") 
if gia_goc < 0:
    print("chi phi kham khong hop le!")

# thuc hien cac phep tinh toan hoa don
tuoi = 2026 - nam_sinh
phu_phi = gia_goc * 0.1
tong_tien = gia_goc + phu_phi

# phan loai tinh trang suc khoe cua benh nhan
if nhiet_do > 38 and so_ngay_benh > 3:
    print("nguy hiem")
elif nhiet_do > 38:
    print("sot cao")
elif nhiet_do > 37.5:
    print("sot nhe")
else:
    print("binh thuong")

# xet muc do uu tien kham chua benh
if nhiet_do > 38 and so_ngay_benh > 3:
    if tuoi > 60:
        print("cap cuu")
    else:
        print("uu tien cao")
else:
    print("binh thuong")

# phan loai muc chi phi bang toan tu ba ngoi
danh_gia = "cao" if tong_tien > 500000 else "thap"
print(danh_gia)