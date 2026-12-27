def tinh_tien_sau_giam(hang, tong_tien):
    if hang == "A":
        return tong_tien * 75 // 100
    if hang == "B":
        return tong_tien * 90 // 100
    raise ValueError("Hang the phai la A hoac B")

def gioi_thieu_hang_the():
    print("Hang A: phi 200000 dong/nam, giam 25%.")
    print("Hang B: phi 100000 dong/nam, giam 10%.")

def chon_hang_the():
    gioi_thieu_hang_the()
    while True:
        hang = input("Chon hang the (A/B): ").strip().upper()
        if hang in ("A", "B"):
            return hang
        print("Vui long chon A hoac B.")
