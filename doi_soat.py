"""Đối soát cuối ngày giữa nhật ký chuyến đi và nhật ký thanh toán của Xanh SM."""


def normalize(code):
    """Có sẵn. Mã chuyến chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return code.strip().upper()


def reconcile(trips, payments):
    """Trả dict gồm ba danh sách mã: chưa thanh toán, không có chuyến và thanh toán trùng."""
    trip_set = set()
    trip_order = []

    for code in trips:
        normalized_code = normalize(code)
        if normalized_code not in trip_set:
            trip_set.add(normalized_code)
            trip_order.append(normalized_code)

    payment_set = set()
    payment_order = []
    payment_counts = {}

    for code, amount in payments:
        normalized_code = normalize(code)
        if normalized_code not in payment_set:
            payment_set.add(normalized_code)
            payment_order.append(normalized_code)

        payment_counts[normalized_code] = payment_counts.get(normalized_code, 0) + 1

    chua_thanh_toan = [code for code in trip_order if code not in payment_set]
    khong_co_chuyen = [code for code in payment_order if code not in trip_set]
    thanh_toan_trung = [code for code in payment_order if payment_counts[code] >= 2]

    return {
        "chua_thanh_toan": chua_thanh_toan,
        "khong_co_chuyen": khong_co_chuyen,
        "thanh_toan_trung": thanh_toan_trung,
    }


def report(result):
    """Tạo ba dòng báo cáo đối soát theo đúng thứ tự yêu cầu."""
    labels = [
        ("chua_thanh_toan", "Chưa thanh toán"),
        ("khong_co_chuyen", "Thanh toán không có chuyến"),
        ("thanh_toan_trung", "Thanh toán trùng"),
    ]
    lines = []

    for key, label in labels:
        codes = result[key]
        code_text = ", ".join(codes) if codes else "không có"
        lines.append(f"{label} ({len(codes)}): {code_text}")

    return lines


if __name__ == "__main__":
    trips = ["CX0001", "CX0002", "cx0003 ", "CX0004", "CX0002", "CX0005"]
    payments = [("CX0001", 125000), ("CX0003", 48000), ("CX0009", 61000), ("cx0001", 125000),
                ("CX0005", 230000), ("CX0001", 125000), ("CX0009", 61000)]
    for line in report(reconcile(trips, payments)):
        print(line)
    big_trips = ["CX%06d" % i for i in range(200000)]
    big_payments = [("CX%06d" % i, 50000) for i in range(1000, 201000)]
    big = reconcile(big_trips, big_payments)
    print("Ngày lớn:", len(big["chua_thanh_toan"]), len(big["khong_co_chuyen"]), len(big["thanh_toan_trung"]))
