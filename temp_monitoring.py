# Sample daily temperatures for a month (in °C)
temperatures = [32, 35, 41, 38, 29, 36, 44, 46, 33, 30, 42, 37, 39, 31, 43, 47, 28, 40, 41, 36, 34, 45, 38, 39, 42, 48, 37, 35, 44, 33]

# 1️⃣ Find hottest and coldest day
hottest = max(temperatures)
coldest = min(temperatures)

# 2️⃣ Replace temperatures above 45°C with "Heat Alert"
processed_temps = ["Heat Alert" if t > 45 else t for t in temperatures]

# 3️⃣ Count number of extreme days (> 40°C)
extreme_days_count = sum(1 for t in temperatures if t > 40)

# 4️⃣ Display results
print("📅 Daily Temperatures (Processed):")
print(processed_temps)

print(f"\n🌡️ Hottest Day: {hottest}°C")
print(f"❄️ Coldest Day: {coldest}°C")
print(f"⚠️ Number of Extreme Days (>40°C): {extreme_days_count}")