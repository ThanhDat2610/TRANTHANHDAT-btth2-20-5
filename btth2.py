total_revenue = 0

high_revenue_days = 0


for day in range(1, 8):

    revenue = int(
        input(f"Nhap doanh thu ngay {day}: ")
    )

    total_revenue += revenue

    if revenue >= 5000000:

        high_revenue_days += 1


average_revenue = total_revenue / 7


print("\nTHONG KE DOANH THU TUAN")

print("Tong doanh thu       :", total_revenue)

print("Doanh thu trung binh :", average_revenue)

print(
    "So ngay dat muc tieu:",
    high_revenue_days
)