 
import csv
import random
import logging
from pathlib import Path
from datetime import date, timedelta

# --------------------------------------------------
# Configuration
# --------------------------------------------------

random.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

FIRST_NAMES = [
    "Rahim", "Karim", "Nadia", "Sadia", "Tanvir",
    "Ayesha", "Hasan", "Nusrat", "Imran", "Farhana",
    "Arif", "Mitu", "Sakib", "Raisa", "Fahim"
]

LAST_NAMES = [
    "Ahmed", "Islam", "Khan", "Hossain", "Rahman",
    "Chowdhury", "Akter", "Begum", "Hasan", "Uddin"
]

CITIES = [
    "Dhaka", "Chattogram", "Khulna",
    "Rajshahi", "Sylhet", "Barishal"
]

PRODUCT_CATEGORIES = [
    "Electronics", "Office Supplies",
    "Furniture", "Accessories"
]

# --------------------------------------------------
# Helper functions
# --------------------------------------------------

def random_date(start_year=2023, end_year=2026):
    start = date(start_year, 1, 1)
    end = date(end_year, 12, 31)
    days = (end - start).days
    return start + timedelta(days=random.randint(0, days))


def random_name():
    return (
        random.choice(FIRST_NAMES)
        + " "
        + random.choice(LAST_NAMES)
    )


def save_csv(filename, rows, fieldnames):
    file_path = OUTPUT_DIR / filename

    with open(
        file_path,
        mode="w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )
        writer.writeheader()
        writer.writerows(rows)

    logging.info(
        "%s created | Rows: %s",
        filename,
        len(rows)
    )


# --------------------------------------------------
# 1. Generate Suppliers
# --------------------------------------------------

def generate_suppliers():
    suppliers = []

    for i in range(1, 101):
        suppliers.append({
            "supplier_id": f"SUP{i:04d}",
            "supplier_name": f"Supplier Company {i}",
            "contact_email": f"supplier{i}@example.com",
            "city": random.choice(CITIES),
            "status": random.choice(["Active", "Inactive"])
        })

    return suppliers


# --------------------------------------------------
# 2. Generate Products
# --------------------------------------------------

def generate_products(suppliers):
    products = []

    for i in range(1, 201):
        supplier = random.choice(suppliers)

        products.append({
            "product_id": f"PROD{i:04d}",
            "product_name": f"Product {i}",
            "category": random.choice(PRODUCT_CATEGORIES),
            "unit_price": round(
                random.uniform(100, 25000), 2
            ),
            "supplier_id": supplier["supplier_id"],
            "status": random.choice(["Active", "Inactive"])
        })

    return products


# --------------------------------------------------
# 3. Generate Customers
# --------------------------------------------------

def generate_customers():
    customers = []

    for i in range(1, 1001):
        name = random_name()
        email_name = name.lower().replace(" ", ".")

        customers.append({
            "customer_id": f"CUST{i:04d}",
            "customer_name": name,
            "email": f"{email_name}{i}@example.com",
            "phone": f"01{random.randint(300000000, 999999999)}",
            "city": random.choice(CITIES),
            "registration_date": random_date().isoformat(),
            "status": random.choice(["Active", "Inactive"])
        })

    # Add 10 missing emails
    for index in random.sample(range(1000), 10):
        customers[index]["email"] = ""

    # Add 10 invalid emails
    for index in random.sample(range(10, 1000), 10):
        customers[index]["email"] = "invalid-email"

    # Add 20 duplicate customer records
    duplicates = random.sample(customers, 20)
    customers.extend([row.copy() for row in duplicates])

    return customers


# --------------------------------------------------
# 4. Generate Business Transactions
# --------------------------------------------------

def generate_transactions(customers, products):
    transactions = []

    valid_customers = customers[:1000]

    for i in range(1, 5001):
        customer = random.choice(valid_customers)
        product = random.choice(products)

        transactions.append({
            "transaction_id": f"TRX{i:05d}",
            "customer_id": customer["customer_id"],
            "product_id": product["product_id"],
            "transaction_date": random_date().isoformat(),
            "quantity": random.randint(1, 10),
            "unit_price": product["unit_price"],
            "record_status": "Valid"
        })

    # 10 transactions with invalid customer IDs
    for index in random.sample(range(5000), 10):
        transactions[index]["customer_id"] = "CUST9999"

    # 15 transactions with negative quantities
    for index in random.sample(range(100, 5000), 15):
        transactions[index]["quantity"] = -random.randint(1, 5)

    # 10 transactions with invalid dates
    for index in random.sample(range(200, 5000), 10):
        transactions[index]["transaction_date"] = "INVALID_DATE"

    # 10 transactions with missing customer IDs
    for index in random.sample(range(300, 5000), 10):
        transactions[index]["customer_id"] = ""

    return transactions


# --------------------------------------------------
# Main execution
# --------------------------------------------------

def main():
    logging.info("Starting dataset generation")

    suppliers = generate_suppliers()
    products = generate_products(suppliers)
    customers = generate_customers()

    transactions = generate_transactions(
        customers,
        products
    )

    save_csv(
        "suppliers.csv",
        suppliers,
        [
            "supplier_id",
            "supplier_name",
            "contact_email",
            "city",
            "status"
        ]
    )

    save_csv(
        "products.csv",
        products,
        [
            "product_id",
            "product_name",
            "category",
            "unit_price",
            "supplier_id",
            "status"
        ]
    )

    save_csv(
        "customers.csv",
        customers,
        [
            "customer_id",
            "customer_name",
            "email",
            "phone",
            "city",
            "registration_date",
            "status"
        ]
    )

    save_csv(
        "business_transactions.csv",
        transactions,
        [
            "transaction_id",
            "customer_id",
            "product_id",
            "transaction_date",
            "quantity",
            "unit_price",
            "record_status"
        ]
    )

    logging.info("All datasets generated successfully")


if __name__ == "__main__":
    main()
