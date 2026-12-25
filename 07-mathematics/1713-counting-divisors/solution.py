# =======================
# Python CP Template
# =======================

import sys
import math
import heapq
import bisect
from collections import defaultdict, deque, Counter
from itertools import combinations, permutations, product, accumulate
from functools import lru_cache, reduce

# Fast input
input = sys.stdin.readline

# Constants
INF = float('inf')
MOD = 10**9 + 7

# =======================
# Input Helpers
# =======================

def read_int():
    return int(input())

def read_ints():
    return map(int, input().split())

def read_list():
    return list(map(int, input().split()))

def read_str():
    return input().strip()

# =======================
# Utility Functions
# =======================

gcd = math.gcd

def lcm(a, b):
    return a // gcd(a, b) * b

# =======================
# Main Logic
# =======================
def solve():
    n = read_int()
    out = []
    LIMIT = 1000
    is_prime = [True] * (LIMIT + 1)
    is_prime[0] = is_prime[1] = False

    for i in range(2, LIMIT + 1):
        if is_prime[i]:
            for j in range(i * i, LIMIT + 1, i):
                is_prime[j] = False
    primes = [i for i in range(2, LIMIT + 1) if is_prime[i]]

    def t(x):
        res = 1
        for p in primes:
            if p * p > x:
                break
            cnt = 0
            while x % p == 0:
                x //= p
                cnt += 1
            res *= (cnt + 1)
        if x > 1:
            res *= 2
        return res

    for _ in range(n):
        x = read_int()
        out.append(t(x))
    print("\n".join(map(str, out)))
        
        
        

# =======================
# Entry Point
# =======================

if __name__ == "__main__":
    solve()
