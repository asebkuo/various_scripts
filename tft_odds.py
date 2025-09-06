import math

def calculate_probability(refreshes):
    hits = 14
    total_balls = 168
    non_hits = total_balls - hits

    probability_hit = hits / total_balls
    probability_non_hit = non_hits / total_balls

    ways_to_arrange = math.comb(5, 1)  # Number of ways to arrange 1 hit among 5 dice

    probability = probability_hit * (probability_non_hit ** 4) * ways_to_arrange

    return probability

def find_refreshes_needed():
    refreshes = 1
    cumulative_probability = calculate_probability(refreshes)

    while cumulative_probability < 0.5:
        refreshes += 1
        cumulative_probability += calculate_probability(refreshes)

    return refreshes

refreshes_needed = find_refreshes_needed()
print(refreshes_needed)
