# Phân tích và thiết kế: ngày kỷ lục lượng sạc VinFast

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lượng sạc | không | `Lượng sạc (kWh): ...` và `Có <n> ngày` | |
| 2. Chọn giải pháp | chuỗi "1" hoặc "2" | `Đang dùng giải pháp <1 hoặc 2>` | `Lỗi: Giải pháp phải là 1 hoặc 2`, giữ giải pháp cũ |
| 3. Tìm kỷ lục | không | `Có <c> ngày kỷ lục: ngày ...` | Không có dữ liệu: `Có 0 ngày kỷ lục: không có` |
| 4. Thêm ngày | số nguyên 0–100000 | `Đã thêm ngày <k>: <v> kWh` | `Lỗi: Lượng sạc phải là số nguyên từ 0 đến 100000`, không thêm |
| 5. Đối chiếu | hạt giống 0–9999, số bộ 1–5000 | khớp hoặc lệch bao nhiêu bộ | `Lỗi: Hạt giống phải là ...`, `Lỗi: Số bộ phải là ...` |
| 6. Đo | không | bảng n và ms của hai giải pháp | |
| 7. Thoát | không | `Tạm biệt!` | Lựa chọn khác 1–7: báo lựa chọn không hợp lệ |

Các bẫy dữ liệu: ngày bằng kỷ lục cũ không phải kỷ lục; ngày đầu 0 kWh vẫn là kỷ lục; list rỗng trả list rỗng; cùng hạt giống và số bộ cho cùng kết quả; giải pháp 2 xử lý 600.000 ngày trong 2 giây.

## 2. Luồng chương trình

```
energy = make_energy(); solution = "2"
lặp:
    in menu, đọc lựa chọn
    1: in lượng sạc và số ngày
    2: đọc giải pháp; choose() hợp lệ thì đổi solution
    3: days = choose(solution)(energy); in kết quả
    4: add_day(energy, chuỗi nhập)
    5: đọc hạt giống, số bộ; compare(records_v1, records_v2, ...)
    6: in benchmark()
    7: in "Tạm biệt!", thoát
    lỗi ValueError: in "Lỗi: ...", về menu
```

## 3. Hai giải pháp: ý tưởng, hình, mã giả

Dữ liệu mẫu (`*` là kỷ lục):

```
ngày  :   1    2    3    4    5    6    7    8    9   10
kWh   : 420  380  510  510  470  640  300  640  655  120
          *         *              *              *
```

**Giải pháp 1 (vét cạn):** với mỗi ngày, so lại với từng ngày đứng trước. Gặp ngày trước lớn hơn hoặc bằng thì không phải kỷ lục.

```
ngày 4 (510):  420? nhỏ hơn   380? nhỏ hơn   510? bằng -> loại
```

```
với i từ 0 đến n-1:
    là_kỷ_lục = đúng
    với j từ 0 đến i-1:
        nếu energy[j] >= energy[i]: là_kỷ_lục = sai; dừng
    nếu là_kỷ_lục: thêm i+1
```

**Giải pháp 2 (một lượt):** chỉ nhớ lượng sạc lớn nhất đã gặp.

```
lớn nhất:  -  -> 420 -> 420 -> 510 -> ... -> 640 -> 655
```

```
lớn_nhất = chưa có
với mỗi (ngày, lượng):
    nếu lớn_nhất chưa có hoặc lượng > lớn_nhất:
        thêm ngày; lớn_nhất = lượng
```

Giá trị khởi đầu là `None` (chưa gặp ngày nào). Nếu khởi đầu bằng 0 thì ngày đầu có 0 kWh sẽ không được tính, vì 0 không lớn hơn 0.

## 4. Chạy tay giải pháp 2 trên dữ liệu mẫu

| Ngày | Lượng sạc | Lớn nhất đã gặp (trước ngày này) | Kỷ lục? |
|---|---|---|---|
| 1 | 420 | chưa có | Có |
| 2 | 380 | 420 | Không |
| 3 | 510 | 420 | Có |
| 4 | 510 | 510 | Không (chỉ bằng) |
| 5 | 470 | 510 | Không |
| 6 | 640 | 510 | Có |
| 7 | 300 | 640 | Không |
| 8 | 640 | 640 | Không (chỉ bằng) |
| 9 | 655 | 640 | Có |
| 10 | 120 | 655 | Không |

Kết quả: ngày 1, 3, 6, 9.

## 5. Đối chiếu theo hạt giống

| Hạt giống | Số bộ | Kết quả |
|---|---|---|
| 7 | 300 | hai giải pháp khớp cả 300 bộ |
| 2026 | 300 | hai giải pháp khớp cả 300 bộ |

Thử một bản sai cố ý (coi ngày **bằng** kỷ lục cũng là kỷ lục, tức dùng `>=`):

| Hạt giống | Lượng sạc 0–5 | Lượng sạc 0–100000 |
|---|---|---|
| 7 | lệch 112/300 bộ | lệch 0/300 bộ |
| 2026 | lệch 119/300 bộ | lệch 0/300 bộ |

Với miền 0–5, các giá trị trùng nhau rất thường xuyên nên trường hợp "bằng kỷ lục" được thử nhiều lần. Với miền 0–100000, hai ngày hiếm khi trùng nhau nên lỗi này lọt qua.

## 6. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | O(n²) xấu nhất | O(n) |
| Bộ nhớ phụ (không kể list kết quả) | O(1) | O(1) |
| Dễ đọc | Bám sát định nghĩa, hai vòng lặp | Ngắn, cần hiểu biến "lớn nhất đã gặp" |
| Dễ bảo trì | Dễ kiểm chứng, hợp làm bản đối chiếu | Ít mã; cần giữ đúng giá trị khởi đầu và dấu `>` |
| Phù hợp bối cảnh (dữ liệu nhiều năm, nhiều trạm) | Chậm dần rõ rệt | Phù hợp |

Phiên bản Python, máy đo: Python 3.12.3, máy ảo Linux.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 500 | 2.1 | 0.02 |
| 1000 | 9.3 | 0.03 |
| 2000 | 39.4 | 0.07 |

| Khi n gấp đôi | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 500 → 1000 | khoảng 4.4 lần | khoảng 1.5 lần |
| 1000 → 2000 | khoảng 4.2 lần | khoảng 2.3 lần |

Giải pháp 1 tăng khoảng 4 lần, đúng với O(n²). Giải pháp 2 tăng khoảng 2 lần, đúng với O(n); số đo rất nhỏ nên tỉ lệ dao động nhiều.

## 7. Lựa chọn

Chọn **giải pháp 2** cho chương trình chính: cùng kết quả, nhanh hơn nhiều, không tốn thêm bộ nhớ đáng kể. Giữ giải pháp 1 làm bản đối chiếu khi sửa mã.
