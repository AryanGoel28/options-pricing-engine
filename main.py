from models.black_scholes import black_scholes_call
from models.greeks import delta_call, gamma, vega
from models.monte_carlo import monte_carlo_call

S = 100
K = 100
T = 1
r = 0.05
sigma = 0.2

bs_price = black_scholes_call(S, K, T, r, sigma)
mc_price = monte_carlo_call(S, K, T, r, sigma)

print("Black–Scholes Call Price:", round(bs_price, 4))
print("Monte Carlo Call Price:", round(mc_price, 4))
print("Delta:", round(delta_call(S, K, T, r, sigma), 4))
print("Gamma:", round(gamma(S, K, T, r, sigma), 6))
print("Vega:", round(vega(S, K, T, r, sigma), 4))
