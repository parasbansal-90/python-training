      # Input: Team names with points
teams = {
    "Team A": 12,
    "Team B": -4,
    "Team C": 25,
    "Team D": 18,
    "Team E": -7
}

# 1️⃣ Replace negative points with 0
for team in teams:
    if teams[team] < 0:
        teams[team] = 0

# 2️⃣ Sort leaderboard (highest to lowest points)
sorted_teams = sorted(teams.items(), key=lambda x: x[1], reverse=True)

# 3️⃣ Find winner and runner-up
winner = sorted_teams[0]
runner_up = sorted_teams[1]

# 4️⃣ Display leaderboard
print("🏆 Leaderboard:")
for team, points in sorted_teams:
    print(f"{team}: {points} points")

print("\n🥇 Winner:", winner[0])
print("🥈 Runner-up:", runner_up[0])