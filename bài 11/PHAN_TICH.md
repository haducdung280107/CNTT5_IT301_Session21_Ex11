# Phân tích và thiết kế: kỳ nghỉ k đêm rẻ nhất

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `window_totals` | `nightly`: `list[int]`, `k`: `int` | `list[int]` tổng giá mọi kỳ nghỉ `k` đêm (`n - k + 1` phần tử) | `k <= 0`: `ValueError("số đêm phải lớn hơn 0")`; `k > n` hoặc rỗng: `[]` |
| `cheapest_stay` | `nightly`: `list[int]`, `k`: `int` | `(checkin_day, total)` rẻ nhất, ưu tiên ngày sớm nhất | `k <= 0`: `ValueError`; `k > n` hoặc rỗng: `None` |
| `stays_within` | `nightly`: `list[int]`, `k`: `int`, `budget`: `int` | `list[int]` ngày nhận phòng có `total <= budget` | `k <= 0`: `ValueError`; `k > n` hoặc rỗng / không đạt: `[]` |
| `stay_report` | `nightly`: `list[int]`, `k`: `int`, `budget`: `int` | `list[str]` gồm 2 dòng báo cáo | `k <= 0`: `ValueError`; `k > n` hoặc rỗng: `["<k> đêm: bảng giá chỉ có <n> đêm"]` |

## 2. Quy trình bốn bước

1. **Lời giải tính lại từ đầu:** Với mỗi ngày nhận phòng `d` từ `0` đến `n - k`, tính `sum(nightly[d:d + k])`.
2. **Phần việc lặp thừa:** Hai cửa sổ liền nhau `d` và `d + 1` trùng nhau `k - 1` đêm ở giữa (`nightly[d + 1 ... d + k - 1]`).
3. **Kỹ thuật bỏ phần lặp:** Dùng cửa sổ trượt kích thước `k`; khi dời sang phải chỉ cộng `nightly[i]` và trừ `nightly[i - k]`.
4. **Cách đối chiếu:** So khớp `window_totals`, `cheapest_stay`, `stays_within` với kết quả duyệt/tính lại bằng `sum(a[i:i + k])` trên bộ sinh ngẫu nhiên và các ca biên.

## 3. Giải thuật window_totals và lưu đồ

- **B1:** Nếu `k <= 0`, ném `ValueError("số đêm phải lớn hơn 0")`.
- **B2:** Đặt `n = len(nightly)`. Nếu `n == 0` hoặc `k > n`, trả `[]`.
- **B3:** Tính tổng cửa sổ đầu `current_total = sum(nightly[:k])`, khởi tạo `totals = [current_total]`.
- **B4:** Với `i` từ `k` đến `n - 1`, cập nhật `current_total = current_total + nightly[i] - nightly[i - k]` và nối vào `totals`.
- **B5:** Trả `totals`.

```text
[Bắt đầu] -> k <= 0? --Có--> raise ValueError("số đêm phải lớn hơn 0")
               | Không
               v
        n == 0 or k > n? --Có--> trả []
               | Không
               v
        total = sum(nightly[:k]); totals = [total]
               |
               v
        for i in range(k, n):
          total = total + nightly[i] - nightly[i - k]
          totals.append(total)
               |
               v
        trả totals -> [Kết thúc]
```
## 4. Chạy tay k = 3

Cửa sổ ban đầu `d = 0`: `800 + 800 + 950 = 2550`.

| i | Thêm nightly[i] | Bớt nightly[i - 3] | Tổng mới | Ngày nhận phòng |
|---|---|---|---|---|
| 3 | `1200` | `800` | `2950` | `1` |
| 4 | `1200` | `800` | `3350` | `2` |
| 5 | `800` | `950` | `3200` | `3` |
| 6 | `750` | `1200` | `2750` | `4` |
| 7 | `750` | `1200` | `2300` | `5` |
| 8 | `800` | `800` | `2300` | `6` |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `stay_report(NIGHTLY, 3, 2500)` | `["3 đêm rẻ nhất: nhận ngày 5, tổng 2300", "Vừa ngân sách 2500: nhận ngày 5, 6, 7"]` | `["3 đêm rẻ nhất: nhận ngày 5, tổng 2300", "Vừa ngân sách 2500: nhận ngày 5, 6, 7"]` |
| `stay_report(NIGHTLY, 3, 2000)` | `["3 đêm rẻ nhất: nhận ngày 5, tổng 2300", "Vừa ngân sách 2000: nhận ngày không có ngày nào"]` | `["3 đêm rẻ nhất: nhận ngày 5, tổng 2300", "Vừa ngân sách 2000: nhận ngày không có ngày nào"]` |
| `stay_report(NIGHTLY, 14, 14000)` | `["14 đêm rẻ nhất: nhận ngày 0, tổng 13150", "Vừa ngân sách 14000: nhận ngày 0"]` | `["14 đêm rẻ nhất: nhận ngày 0, tổng 13150", "Vừa ngân sách 14000: nhận ngày 0"]` |
| `stay_report(NIGHTLY, 15, 9999)` | `["15 đêm: bảng giá chỉ có 14 đêm"]` | `["15 đêm: bảng giá chỉ có 14 đêm"]` |
| `window_totals(NIGHTLY, 1)` | `NIGHTLY` | `NIGHTLY` |
| `window_totals(NIGHTLY, 0)` | `ValueError("số đêm phải lớn hơn 0")` | `ValueError("số đêm phải lớn hơn 0")` |

## 6. Độ phức tạp, số phép cộng

- **Tính lại từ đầu:** thời gian $O((n - k + 1) \cdot k)$, bộ nhớ phụ $O(n - k + 1)$ cho `totals`. Với `n = 365.000, k = 90.000`, số cửa sổ là `275.001`, tốn khoảng `275.001 * 90.000 ≈ 2,475e10` phép cộng.
- **Cửa sổ trượt:** thời gian $O(n)$, bộ nhớ phụ $O(n - k + 1)$ cho `totals`. Với `n = 365.000, k = 90.000`, chỉ tốn `365.000` phép cộng (tính cửa sổ đầu + trượt hết mảng).
