# Sample product prices in cart (in ₹)
cart_prices = [1200, 1500, 2000, 1500, 800, 1200]  # duplicates included

# 1️⃣ Remove duplicate items
unique_prices = list(set(cart_prices))

# 2️⃣ Calculate total
total = sum(unique_prices)

# 3️⃣ Apply 10% discount if total > 5000
if total > 5000:
    discount = total * 0.10
else:
    discount = 0
total_after_discount = total - discount

# 4️⃣ Add GST 18%
gst = total_after_discount * 0.18
final_amount = total_after_discount + gst

# 5️⃣ Display results
print("🛒 Cart after removing duplicates:", unique_prices)
print(f"💰 Total before discount: ₹{total:.2f}")
print(f"💸 Discount applied: ₹{discount:.2f}")
print(f"🧾 Total after discount: ₹{total_after_discount:.2f}")
print(f"🛍️ GST @18%: ₹{gst:.2f}")
print(f"💵 Final Payable Amount: ₹{final_amount:.2f}")