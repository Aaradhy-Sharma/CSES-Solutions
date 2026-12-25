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
    pass

# =======================
# Entry Point
# =======================

if __name__ == "__main__":
    solve()
