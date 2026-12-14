
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

products = {
    "Laptop": 55000,
    "Smartphone": 25000,
    "Headphones": 2000,
    "Keyboard": 1200,
    "Mouse": 700,
    "Monitor": 12000,
    "Tablet": 18000,
    "Smartwatch": 5000,
    "Speaker": 3000,
    "Webcam": 2500,
}

cities = [
    "Chennai", "Coimbatore", "Bengaluru",
    "Hyderabad", "Mumbai", "Delhi",
    "Pune", "Kochi", "Madurai", "Trichy"
]

columns = [
    "Order ID",
    "Product",
    "Quantity Ordered",
    "Price Each",
    "Order Date",
    "Purchase Address",
]


def generate_monthly_data(month, year, count):
    rows = []

    for i in range(count):
        product = random.choice(list(products.keys()))
        quantity = random.randint(1, 5)
        price = products[product]

        day = random.randint(
            1,
            (datetime(year, month % 12 + 1, 1) -
             timedelta(days=1)).day
            if month < 12 else 31
        )

        hour = random.randint(8, 22)
        minute = random.randint(0, 59)

        order_date = datetime(
            year, month, day, hour, minute
        )

        city = random.choice(cities)
        street = f"{random.randint(1, 999)} Main Road"

        address = f"{street}, {city}, India"

        rows.append([
            f"ORD-{month:02d}-{i + 1:04d}",
            product,
            quantity,
            price,
            order_date.strftime("%m/%d/%y %H:%M"),
            address,
        ])

    return rows


def main():
    months = [1, 2, 3, 4, 5, 6]
    year = 2026

    for group in range(3):
        file_path = DATA_DIR / f"sales_part_{group + 1}.csv"

        all_rows = []

        for month in months[group * 2:(group + 1) * 2]:
            all_rows.extend(
                generate_monthly_data(month, year, 300)
            )

        # Add a duplicate and an invalid row for cleaning practice.
        if all_rows:
            all_rows.append(all_rows[0].copy())
            all_rows.append([
                "ORD-INVALID", "Laptop", "", 55000,
                "invalid-date", "Unknown Address"
            ])

        with open(file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(columns)
            writer.writerows(all_rows)

        print(f"Created: {file_path} ({len(all_rows)} records)")

    print("\nSales dataset generation completed!")


if __name__ == "__main__":
    main()
