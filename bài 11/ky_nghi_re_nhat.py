def window_totals(nightly, k):
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")

    num_nights = len(nightly)
    if num_nights == 0 or k > num_nights:
        return []
    current_total = sum(nightly[:k])
    totals = [current_total]
    for i in range(k, num_nights):
        current_total = current_total + nightly[i] - nightly[i - k]
        totals.append(current_total)
    return totals

def cheapest_stay(nightly, k):
    totals = window_totals(nightly, k)
    if not totals:
        return None
    best_day = 0
    best_total = totals[0]
    for day in range(1, len(totals)):
        if totals[day] < best_total:
            best_total = totals[day]
            best_day = day
    return best_day, best_total

def stays_within(nightly, k, budget):
    totals = window_totals(nightly, k)
    return [day for day, total in enumerate(totals) if total <= budget]

def stay_report(nightly, k, budget):
    num_nights = len(nightly)
    if k > 0 and (num_nights == 0 or k > num_nights):
        return [f"{k} đêm: bảng giá chỉ có {num_nights} đêm"]
    best = cheapest_stay(nightly, k)
    if best is None:
        return [f"{k} đêm: bảng giá chỉ có {num_nights} đêm"]
    best_day, best_total = best
    eligible_days = stays_within(nightly, k, budget)
    days_text = ", ".join(str(day) for day in eligible_days) if eligible_days else "không có ngày nào"

    return [
        f"{k} đêm rẻ nhất: nhận ngày {best_day}, tổng {best_total}",
        f"Vừa ngân sách {budget}: nhận ngày {days_text}",
    ]

if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]
    for k, budget in [(3, 2500), (3, 2000), (14, 14000), (15, 9999)]:
        for line in stay_report(nightly, k, budget):
            print(line)
    try:
        stay_report(nightly, 0, 1000)
    except ValueError as error:
        print("Lỗi:", error)