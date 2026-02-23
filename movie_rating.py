# Sample movie ratings
ratings = [5, 4, 3, 5, 2, 6, 0, 4, 5, 3, -1, 5]

# 1️⃣ Remove invalid ratings (valid ratings: 1–5)
valid_ratings = [r for r in ratings if 1 <= r <= 5]

# 2️⃣ Find average rating
average_rating = sum(valid_ratings) / len(valid_ratings)

# 3️⃣ Count number of 5-star ratings
five_star_count = valid_ratings.count(5)

# 4️⃣ Sort ratings in ascending order
sorted_ratings = sorted(valid_ratings)

# 5️⃣ Display results
print("🎬 Valid Ratings:", valid_ratings)
print(f"📊 Average Rating: {average_rating:.2f}")
print(f"⭐ Number of 5-Star Ratings: {five_star_count}")
print("🔢 Ratings Sorted Ascending:", sorted_ratings)