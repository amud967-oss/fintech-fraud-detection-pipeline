import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("transaction .csv")

print(df['Status'].value_counts())

df['Status'].value_counts().plot(kind='bar', color=['green', 'red'])
plt.title("Fintech Transaction - NORMAL vs SUSPICIOUS")
plt.xlabel("Status")
plt.ylabel("Number of Transactions")
plt.show()

print(f"Total Amount: #{df['Amount'].sum():,}")
print(f"Highest Transaction: #{df['Amount'].max():,}")