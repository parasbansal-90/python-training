# Sample student scores
scores = {
    "Alice": 28,
    "Bob": 33,
    "Charlie": 45,
    "David": 31,
    "Eva": 38,
    "Frank": 22,
    "Grace": 50
}

# 1️⃣ Remove lowest 2 scores
sorted_scores = sorted(scores.items(), key=lambda x: x[1])  # sort ascending by score
scores_removed = dict(sorted_scores[2:])  # remove first 2 (lowest)

# 2️⃣ Add grace marks of 5 to students scoring between 30–35
for student, score in scores_removed.items():
    if 30 <= score <= 35:
        scores_removed[student] += 5

# 3️⃣ Count number of students passed (≥ 40)
pass_count = sum(1 for score in scores_removed.values() if score >= 40)

# 4️⃣ Display results
print("📊 Processed Scores:")
for student, score in scores_removed.items():
    print(f"{student}: {score}")

print(f"\n✅ Number of students passed (≥40): {pass_count}")