# Sample transactions (₹)
transactions = [15000, -5000, 8000, -12000, 20000, -7000, 3000, 12000]

# 1️⃣ Calculate total balance
total_balance = sum(transactions)

# 2️⃣ Find largest withdrawal
withdrawals = [t for t in transactions if t < 0]
largest_withdrawal = min(withdrawals) if withdrawals else 0  # most negative value

# 3️⃣ Count number of deposits greater than ₹10,000
large_deposits_count = sum(1 for t in transactions if t > 10000)

# 4️⃣ Display results
print("💰 Total Balance: ₹{:.2f}".format(total_balance))
print("🏦 Largest Withdrawal: ₹{:.2f}".format(abs(largest_withdrawal)))
print("📈 Number of Deposits > ₹10,000:", large_deposits_count)