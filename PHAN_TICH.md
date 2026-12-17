# PHAN_TICH.md

## 1. Phân tích Input / Output

### \`normalize(code)\` (có sẵn)
- Đầu vào: \`code\`, chuỗi mã chuyến.
- Đầu ra: chuỗi đã bỏ khoảng trắng ở hai đầu và chuyển thành chữ in hoa.
- Ví dụ: \`" cx0003 "\` thành \`"CX0003"\`. Vì vậy các cách viết khác hoa/thường của cùng mã được xem là một mã.
- Thời gian: O(L), với L là độ dài chuỗi mã; bộ nhớ tạo chuỗi kết quả O(L).

### \`reconcile(trips, payments)\`
- Đầu vào:
  - \`trips\`: list các chuỗi mã chuyến; có thể rỗng, lặp hoặc khác kiểu chữ/khoảng trắng.
  - \`payments\`: list các tuple \`(mã_chuyến, số_tiền)\`; có thể rỗng, một mã có nhiều giao dịch.
- Đầu ra: dict có đúng ba khóa và mỗi giá trị là list mã đã chuẩn hóa:
  - \`chua_thanh_toan\`: mã có trong chuyến nhưng không có trong thanh toán.
  - \`khong_co_chuyen\`: mã có trong thanh toán nhưng không có trong chuyến.
  - \`thanh_toan_trung\`: mã có ít nhất hai giao dịch thanh toán.
- Các list giữ thứ tự xuất hiện lần đầu trong nguồn tương ứng và không lặp mã.
- Các bẫy:
  1. Mã lặp trong \`trips\` chỉ được lưu một lần, không làm tăng số thanh toán.
  2. Hai hoặc nhiều cặp thanh toán cùng mã tạo một mục trong \`thanh_toan_trung\`, bất kể mã có chuyến hay không.
  3. Chuẩn hóa cả hai nguồn trước khi so sánh.
  4. Nếu một hoặc hai nguồn rỗng, các danh sách kết quả tương ứng vẫn hợp lệ và có thể rỗng.
  5. Dùng set/dict để kiểm tra thành viên trung bình O(1), tránh tìm kiếm tuyến tính trên list.

### \`report(result)\`
- Đầu vào: dict kết quả do \`reconcile\` trả về, gồm ba khóa nói trên và các list mã.
- Đầu ra: list đúng ba chuỗi, theo thứ tự \`chua_thanh_toan\`, \`khong_co_chuyen\`, \`thanh_toan_trung\`.
- Mỗi dòng có dạng \`Tên (số_lượng): danh_sách\`; nếu list rỗng thì phần danh sách là \`không có\`.
- Ví dụ list rỗng: \`Chưa thanh toán (0): không có\`.

## 2. Thiết kế cấu trúc dữ liệu

Trong \`reconcile\` sử dụng các cấu trúc sau:

| Cấu trúc | Lưu gì? | Mục đích |
|---|---|---|
| \`trip_set\` | Các mã chuyến đã chuẩn hóa, không trùng | Tra cứu mã có chuyến trung bình O(1), đồng thời nhận biết chuyến gửi lại |
| \`trip_order\` | Mã chuyến duy nhất theo lần xuất hiện đầu tiên | Giữ đúng thứ tự khi tạo danh sách chưa thanh toán |
| \`payment_set\` | Các mã đã xuất hiện trong thanh toán | Tra cứu mã có thanh toán trung bình O(1) |
| \`payment_order\` | Mã thanh toán duy nhất theo lần xuất hiện đầu tiên | Giữ đúng thứ tự cho hai danh sách lấy từ nguồn thanh toán |
| \`payment_counts\` | Dict \`mã: số_lần_thanh_toán\` | Phân biệt mã có một giao dịch với mã có từ hai giao dịch |

Cách làm:
1. Duyệt \`trips\`, chuẩn hóa mã. Nếu chưa có trong \`trip_set\`, thêm vào set và \`trip_order\`.
2. Duyệt \`payments\`, chuẩn hóa mã. Nếu chưa có trong \`payment_set\`, thêm vào set và \`payment_order\`. Mỗi lần gặp mã thì tăng \`payment_counts[mã]\`.
3. Duyệt \`trip_order\`, mã nào không thuộc \`payment_set\` thì đưa vào \`chua_thanh_toan\`.
4. Duyệt \`payment_order\`, mã nào không thuộc \`trip_set\` thì đưa vào \`khong_co_chuyen\`; mã có \`payment_counts[mã] >= 2\` thì đưa vào \`thanh_toan_trung\`.

Không cần sắp xếp: hai list thứ tự đã giữ vị trí xuất hiện đầu tiên. Mỗi danh sách kết quả được tạo từ một list không trùng nên không thể lặp mã.

## 3. Chạy tay với kịch bản đề bài

Dữ liệu:

\`\`\`python
trips = ["CX0001", "CX0002", "cx0003 ", "CX0004", "CX0002", "CX0005"]
payments = [("CX0001", 125000), ("CX0003", 48000), ("CX0009", 61000),
            ("cx0001", 125000), ("CX0005", 230000), ("CX0001", 125000),
            ("CX0009", 61000)]
\`\`\`

### Sau khi duyệt xong \`trips\`

- \`CX0001\`: chưa có nên thêm vào set và list.
- \`CX0002\`: chưa có nên thêm.
- \`cx0003 \`: chuẩn hóa thành \`CX0003\`, thêm.
- \`CX0004\`: thêm.
- \`CX0002\` lần nữa: đã có trong set nên bỏ qua.
- \`CX0005\`: thêm.

Kết quả:

\`\`\`python
trip_set = {"CX0001", "CX0002", "CX0003", "CX0004", "CX0005"}
trip_order = ["CX0001", "CX0002", "CX0003", "CX0004", "CX0005"]
\`\`\`

### Sau khi duyệt xong \`payments\`

- Lần lượt mã chuẩn hóa: \`CX0001\`, \`CX0003\`, \`CX0009\`, \`CX0001\`, \`CX0005\`, \`CX0001\`, \`CX0009\`.
- \`payment_order\` chỉ ghi lần đầu; \`payment_counts\` tăng ở mọi lần gặp.

\`\`\`python
payment_set = {"CX0001", "CX0003", "CX0009", "CX0005"}
payment_order = ["CX0001", "CX0003", "CX0009", "CX0005"]
payment_counts = {
    "CX0001": 3,
    "CX0003": 1,
    "CX0009": 2,
    "CX0005": 1,
}
\`\`\`

Đối chiếu:
- Trong \`trip_order\`, không có thanh toán: \`CX0002\`, \`CX0004\`.
- Trong \`payment_order\`, không có chuyến: \`CX0009\`.
- Có ít nhất hai thanh toán: \`CX0001\`, \`CX0009\`.

Kết quả cuối:

\`\`\`python
{
    "chua_thanh_toan": ["CX0002", "CX0004"],
    "khong_co_chuyen": ["CX0009"],
    "thanh_toan_trung": ["CX0001", "CX0009"],
}
\`\`\`

## 4. Vì sao không dùng \`list(set(...))\`?

Set không lưu thứ tự xuất hiện. Ví dụ:

\`\`\`python
codes = ["CX3", "CX1", "CX2", "CX1"]
print(list(set(codes)))
\`\`\`

Kết quả có thể là \`['CX1', 'CX2', 'CX3']\` hoặc một thứ tự khác, không đảm bảo là \`['CX3', 'CX1', 'CX2']\` như nguồn ban đầu. Báo cáo cần theo thứ tự thời gian, vì vậy dùng set chỉ để kiểm tra đã gặp hay chưa, còn list riêng để giữ thứ tự.

## 5. Chi phí nếu dùng \`in\` trên list

Nếu có 200.000 mã thanh toán và kiểm tra 200.000 chuyến bằng \`code in payment_codes\`, mỗi lần tìm kiếm trên list có thể phải so sánh tới 200.000 phần tử.

- Trường hợp xấu nhất: \`200.000 × 200.000 = 40.000.000.000\` phép so sánh, tức khoảng **40 tỷ**.
- Nếu vị trí khớp phân bố đều, trung bình khoảng 100.000 phép so sánh mỗi lần, tương đương khoảng **20 tỷ** phép so sánh cho 200.000 lần tra.

Dùng set/dict giúp mỗi lần tra cứu trung bình O(1), nên tổng thời gian xử lý hai nguồn là tuyến tính theo số phần tử.

## 6. Bộ dữ liệu thử và kết quả

Các kết quả mong đợi dưới đây được tính từ quy tắc nghiệp vụ trước khi chạy chương trình. Cột kết quả chạy thật được đối chiếu bằng các test trong \`test_doi_soat.py\` và chạy trực tiếp \`python doi_soat.py\`.

| # | \`trips\` | \`payments\` | Kết quả mong đợi (chưa thanh toán; không có chuyến; thanh toán trùng) | Kết quả chạy thật |
|---|---|---|---|---|
| 1. Kịch bản chính | [CX1, CX2, cx3 , CX4, CX2, CX5] | [CX1, CX3, CX9, cx1, CX5, CX1, CX9] | [CX2, CX4]; [CX9]; [CX1, CX9] | Khớp: [CX2, CX4]; [CX9]; [CX1, CX9] |
| 2. Chuyến gửi lại | [CX1, CX1, CX1] | [] | [CX1]; []; [] | Khớp |
| 3. Mã chuẩn hóa | [ cx7 ] | [(CX7, 1)] | []; []; [] | Khớp |
| 4. Thanh toán trùng 3 lần và không có chuyến | [] | [(CX9, 1), (cx9, 2), (CX9, 3)] | []; [CX9]; [CX9] | Khớp |
| 5. Hai nguồn rỗng | [] | [] | []; []; [] | Khớp |
| 6. Mã thanh toán có chuyến và mã lạ | [CX2, CX1] | [(CX1, 1), (CX8, 2)] | [CX2]; [CX8]; [CX8] | Khớp |

Kiểm thử tự động gồm năm test có sẵn: ba danh sách kết quả, chuyến lặp, dữ liệu rỗng, định dạng báo cáo và dữ liệu lớn 200.000 phần tử. Test dữ liệu lớn yêu cầu hoàn thành trong 2 giây.

## 7. Độ phức tạp

Ký hiệu:
- \`n\`: số phần tử trong \`trips\`.
- \`m\`: số giao dịch trong \`payments\`.
- \`u\`: số mã chuyến duy nhất sau chuẩn hóa (\`u <= n\`).
- \`v\`: số mã thanh toán duy nhất sau chuẩn hóa (\`v <= m\`).
- \`L\`: độ dài mã trung bình; thao tác chuẩn hóa một mã tốn O(L).

| Hàm / bước | Thời gian trung bình | Bộ nhớ phụ | Lý do |
|---|---:|---:|---|
| \`normalize(code)\` | O(L) | O(L) cho chuỗi kết quả | \`strip\` và \`upper\` tạo chuỗi đã chuẩn hóa |
| Duyệt \`trips\` tạo \`trip_set\`, \`trip_order\` | O(n) (bỏ qua chi phí độ dài chuỗi) | O(u) | Mỗi mã tra set trung bình O(1), chỉ thêm lần đầu |
| Duyệt \`payments\` tạo \`payment_set\`, \`payment_order\`, \`payment_counts\` | O(m) (bỏ qua chi phí độ dài chuỗi) | O(v) | Mỗi giao dịch cập nhật dict/set trung bình O(1) |
| Tạo ba danh sách kết quả | O(u + v) | O(u + v) tối đa | Duyệt hai list thứ tự đúng một lần, mỗi phép tra set/dict trung bình O(1) |
| \`reconcile\` tổng thể | **O(n + m)** trung bình (hoặc O((n+m)L) nếu tính chuẩn hóa chuỗi) | **O(u + v)** | Các lượt duyệt tuyến tính, không có vòng lặp lồng nhau |
| \`report(result)\` | O(S) | O(S) cho các chuỗi kết quả | \`S\` là tổng số ký tự được ghép vào ba dòng; mỗi mã được nối một lần |

Set/dict có thể có trường hợp xấu do va chạm băm, nhưng độ phức tạp tra cứu trung bình là O(1), phù hợp yêu cầu dữ liệu lớn. Không dùng \`collections\`.
