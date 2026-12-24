# Thẻ thành viên quán cà phê
Chương trình nhận hạng thẻ A hoặc B và tổng tiền hóa đơn (đồng), rồi trả ra số tiền sau giảm giá. Hạng A: phí 200.000 đồng/năm, giảm 25%; hạng B: phí 100.000 đồng/năm, giảm 10%. Phí năm chỉ được giới thiệu, không cộng vào hóa đơn.
## Sơ đồ gọi hàm
- main() -> chon_hang_the() -> gioi_thieu_hang_the()
- main() -> nhap_tong_tien()
- main() -> tinh_tien_sau_giam(hang, tong_tien)
## Cách chạy
Chạy: python the_thanh_vien.py. Nhập A hoặc B và tổng tiền nguyên không âm. Ví dụ: A, 120000 -> 90000; B, 120000 -> 108000; A, 0 -> 0.
