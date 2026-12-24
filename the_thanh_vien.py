def tinh_tien_sau_giam(hang, tong_tien):
    """Tinh tien sau giam: A 25%, B 10%.
    Args: hang (str A/B), tong_tien (int >= 0, dong).
    Returns: int, tien sau giam, lam tron xuong den dong.
    """
    if hang == "A":
        return tong_tien * 75 // 100
    if hang == "B":
        return tong_tien * 90 // 100
    raise ValueError("Hang the phai la A hoac B")
