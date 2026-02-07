# This experiment tests the convergence rate of different series approximations to π using three methods:
1. Leibniz series (alternating harmonic)
2. Nilakantha series
3. Chudnovsky algorithm
We'll compare their convergence speed and accuracy.
# Verified: No (simulated)

import numpy as np

def leibniz_pi(n):
    """Leibniz formula for π: π/4 = 1 - 1/3 + 1/5 - 1/7 + ..."""
    series = sum((-1)**k / (2*k + 1) for k in range(n))
    return 4 * series

def nilakantha_pi(n):
    """Nilakantha series for π: 3 + 4/(2*3*4) - 4/(4*5*6) + 4/(6*7*8) - ..."""
    result = 3.0
    for i in range(1, n+1):
        term = 4.0 / (i*2 * (i*2+1) * (i*2+2))
        result += term if i % 2 else -term
    return result

def chudnovsky_pi(n):
    """Chudnovsky algorithm for π"""
    sum = 0
    for k in range(n):
        num = (-1)**k * np.math.factorial(6*k) * (13591409 + 545140134*k)
        den = np.math.factorial(3*k) * (np.math.factorial(k))**3 * 640320**(3*k + 3/2)
        sum += num / den
    return 426880 * np.sqrt(10005) / sum

# Test each method with increasing terms
terms = [10, 100, 1000]
real_pi = np.pi

print("Convergence to π with increasing terms:")
print("-" * 50)
for n in terms:
    l_pi = leibniz_pi(n)
    n_pi = nilakantha_pi(n)
    c_pi = chudnovsky_pi(n)
    
    print(f"\nTerms: {n}")
    print(f"Leibniz error:    {abs(l_pi - real_pi):.10f}")
    print(f"Nilakantha error: {abs(n_pi - real_pi):.10f}")
    print(f"Chudnovsky error: {abs(c_pi - real_pi):.10f}")
