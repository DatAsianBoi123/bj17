# BJ17: When to hit on a 17 in blackjack.

# We separate denominations into two buckets:
# LOW: A-4      16 cards
# HIGH: 5-K     36 cards
# It's separated like this so drawing a LOW card means we don't bust on a 17 (other then when you have an A 6, in which case you should always hit)
# and when we draw a HIGH card we will bust.

# To figure out when it is more likely to successfully hit when holding a 17 we can count cards as follows:
# When no cards are out of the deck, the count starts at 0.
# When a LOW card is drawn out of the deck, the count increase by 1.
# When a HIGH card is drawn out of the deck, the count decrease by 1.
# Thus, having a higher count means HIGH cards were drawn from the deck more than LOW cards.
# Past a certain count, we are more likely to draw a LOW card than a HIGH card.
# This is what we want to simulate and calculate: The probability of drawing a LOW card given a certain count.

# Start with a full deck of 52 cards (shuffled) and a count of 0.
# Draw cards until the deck runs out, adjusting the count as needed.
# Additionally, keep track of how many LOW cards were drawn out of the deck at that certain count.
# Repeat this process many times.

# Finally, calculate the probability of drawing a LOW card for each count.
# It should be ~0.5 at a count of -20, with the probability increasing as count decreases.
import random
from collections import defaultdict

# Settings
NUM_TRIALS = 100_000  # how many decks to simulate
MIN_DRAWS = 1_000     # ignore counts that show up too rarely to trust

# Deck: 16 LOW cards (A-4) and 36 HIGH cards (5-K)
deck = ["LOW"] * 16 + ["HIGH"] * 36

# For each count, remember how many draws happened and how many were LOW
draws = defaultdict(int)
lows = defaultdict(int)

for _ in range(NUM_TRIALS):
    random.shuffle(deck)  # new random order each time
    count = 0             # count starts at 0

    for card in deck:
        draws[count] += 1       # we drew a card while at this count
        if card == "LOW":
            lows[count] += 1    # it was a LOW card
            count += 1          # LOW: count goes up
        else:
            count -= 1          # HIGH: count goes down

# Print the results
print("Count   Draws   P(LOW)")
best = None
for count in sorted(draws):
    if draws[count] < MIN_DRAWS:
        continue  # skip rare counts
    p = lows[count] / draws[count]
    print(f"{count:>5} {draws[count]:>7} {p:>8.3f}")
    if p > 0.5:
        best = count  # keeps updating, so it ends as the highest count above 0.5

# The answer
if best is not None:
    print(f"\nHit on 17 when the count is {best} or lower.")
else:
    print("\nNo count had P(LOW) above 0.5.")