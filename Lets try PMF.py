from scipy.stats import binom

n = 10
p = 0.5

probability = 0

for x in range(2, 5):
    probability += binom.pmf(x, n, p)

print("Probability of getting between 2 and 4 heads:", probability)
