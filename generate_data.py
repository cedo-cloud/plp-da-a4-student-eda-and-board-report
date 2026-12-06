import numpy as np
import pandas as pd

# ==========================================
# 1. Student Performance Dataset (Seed 55)
# ==========================================
rng_student = np.random.default_rng(55)
n = 1200
students = pd.DataFrame({
    "student_id": range(1, n + 1),
    "county": rng_student.choice(["Nairobi", "Kisumu", "Nakuru", "Mombasa", "Nyeri", "Turkana"], n),
    "school_type": rng_student.choice(["Public", "Private"], n, p=[0.75, 0.25]),
    "gender": rng_student.choice(["F", "M"], n),
    "attendance_rate": rng_student.beta(8, 2, n).round(2),
    "study_hours": rng_student.gamma(2.5, 2.0, n).round(1),
})

base = (35 + 30 * students["attendance_rate"] + 2.2 * students["study_hours"]
        + np.where(students["school_type"] == "Private", 6, 0))

students["math"] = (base + rng_student.normal(0, 8, n)).clip(0, 100).round(0)
students["english"] = (base + rng_student.normal(3, 7, n)).clip(0, 100).round(0)
students["science"] = (base + rng_student.normal(-2, 9, n)).clip(0, 100).round(0)
students.to_csv("student_performance.csv", index=False)
print("Generated student_performance.csv")

# ==========================================
# 2. Duka Electronics Dataset (Seed 2026)
# ==========================================
rng_duka = np.random.default_rng(2026)
dates = pd.date_range(start="2026-01-01", end="2026-06-30", freq="D")
branches = ["Nairobi", "Eldoret", "Kisumu", "Mombasa", "Nakuru"]
products = ["Laptops", "Phones", "Accessories", "Appliances"]
channels = ["In-Store", "Online", "WhatsApp"]

records = []
for date in dates:
    # Simulate Q1 vs Q2 trends mentioned in notes
    month = date.month
    for branch in branches:
        base_vol = 50
        if branch == "Nairobi": base_vol = 150
        elif branch == "Eldoret" and month > 3: base_vol = 80 # Q2 growth
        elif branch in ["Mombasa", "Nakuru"] and month > 3: base_vol = 30 # Q2 drop
        
        daily_orders = rng_duka.poisson(base_vol)
        for _ in range(daily_orders):
            records.append({
                "order_id": f"ORD-{rng_duka.integers(10000, 99999)}",
                "order_date": date.strftime("%Y-%m-%d"),
                "branch": branch,
                "product": rng_duka.choice(products),
                "channel": rng_duka.choice(channels, p=[0.5, 0.3, 0.2]),
                "quantity": rng_duka.integers(1, 4),
                "unit_price": rng_duka.choice([1500, 5000, 15000, 45000])
            })

duka_sales = pd.DataFrame(records)
duka_sales["revenue"] = duka_sales["quantity"] * duka_sales["unit_price"]
duka_sales.to_csv("duka_sales.csv", index=False)
print("Generated duka_sales.csv")