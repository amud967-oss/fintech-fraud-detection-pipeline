from faker import Faker
import random
import pandas as pd
from datetime import datetime

fake = Faker()
banks = ["Opay", "ZenithBanK", "GTBank", "FirstBank", "SterlingBank"]
cities = ["Lagos", "Abuja", "Ibadan", "Jos", "Port Harcourt", "Kano"]

transactions = []
for i in range(10):
    amount = random.randint(1000, 100000)
    status = "SUSPICIOUS" if amount > 500000 else "NORMAL"

    transactions.append({
        "Name": fake.name(),
        "Bank": random.choice(banks),
        "City": random.choice(cities),
        "amount": amount,
        "Status": status,
        "Time": datetime.now()
    })

    df = pd.DataFrame(transactions)
    df.to_csv("transaction.csv", index=False)
    

    print(f"#{amount:,} | {status}")
    print("done")
