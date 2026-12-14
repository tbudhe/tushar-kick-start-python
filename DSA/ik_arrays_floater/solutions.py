"""Reference solutions — look ONLY after you've tried practice.py.
Run: python solutions.py   (all should pass)
"""
from bisect import bisect_left, bisect_right
from collections import Counter, deque


# =================== PREFIX SUM ===================
def subarraySum(nums, k):                       # 560
    count, prefix, seen = 0, 0, {0: 1}
    for x in nums:
        prefix += x
        count += seen.get(prefix - k, 0)        # earlier prefix p with prefix - p == k
        seen[prefix] = seen.get(prefix, 0) + 1
    return count


def subarraysDivByK(nums, k):                   # 974
    count, prefix, seen = 0, 0, {0: 1}
    for x in nums:
        prefix = (prefix + x) % k               # Python % is already non-negative
        count += seen.get(prefix, 0)
        seen[prefix] = seen.get(prefix, 0) + 1
    return count


def findMaxLength(nums):                        # 525
    best, prefix, first = 0, 0, {0: -1}         # treat 0 as -1 -> find longest sum 0
    for i, x in enumerate(nums):
        prefix += 1 if x == 1 else -1
        if prefix in first:
            best = max(best, i - first[prefix])
        else:
            first[prefix] = i                   # keep FIRST index -> longest
    return best


def checkSubarraySum(nums, k):                  # 523
    prefix, first = 0, {0: -1}
    for i, x in enumerate(nums):
        prefix = (prefix + x) % k
        if prefix in first:
            if i - first[prefix] >= 2:
                return True
        else:
            first[prefix] = i
    return False


def maxSubArrayLen(nums, k):                    # 325
    best, prefix, first = 0, 0, {0: -1}
    for i, x in enumerate(nums):
        prefix += x
        if prefix - k in first:
            best = max(best, i - first[prefix - k])
        if prefix not in first:
            first[prefix] = i
    return best


def numOfSubarraysOddSum(arr):                  # 1524
    odd, even, prefix, count = 0, 1, 0, 0       # even=1 for empty prefix
    for x in arr:
        prefix += x
        if prefix % 2:
            count += even; odd += 1
        else:
            count += odd; even += 1
    return count % (10**9 + 7)


# =================== FIXED SLIDING WINDOW ===================
def findMaxAverage(nums, k):                    # 643
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best / k


def maxSatisfied(customers, grumpy, minutes):   # 1052
    base = sum(c for c, g in zip(customers, grumpy) if g == 0)
    extra = best = 0
    for i in range(len(customers)):
        if grumpy[i]:
            extra += customers[i]
        if i >= minutes and grumpy[i - minutes]:
            extra -= customers[i - minutes]
        best = max(best, extra)
    return base + best


def maxVowels(s, k):                            # 1456
    vowels = set("aeiou")
    cur = sum(c in vowels for c in s[:k])
    best = cur
    for i in range(k, len(s)):
        cur += (s[i] in vowels) - (s[i - k] in vowels)
        best = max(best, cur)
    return best


def checkInclusion(s1, s2):                     # 567
    k = len(s1)
    if k > len(s2):
        return False
    need, window = Counter(s1), Counter(s2[:k])
    if window == need:
        return True
    for i in range(k, len(s2)):
        window[s2[i]] += 1
        window[s2[i - k]] -= 1
        if window[s2[i - k]] == 0:
            del window[s2[i - k]]
        if window == need:
            return True
    return False


def maxSlidingWindow(nums, k):                  # 239  monotonic deque
    dq, out = deque(), []                       # indices, values decreasing
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] < x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out


# =================== VARIABLE SLIDING WINDOW ===================
def lengthOfLongestSubstring(s):                # 3
    last, left, best = {}, 0, 0
    for i, c in enumerate(s):
        if c in last and last[c] >= left:
            left = last[c] + 1
        last[c] = i
        best = max(best, i - left + 1)
    return best


def totalFruit(fruits):                         # 904  = longest window with <= 2 distinct
    count, left, best = {}, 0, 0
    for i, f in enumerate(fruits):
        count[f] = count.get(f, 0) + 1
        while len(count) > 2:
            count[fruits[left]] -= 1
            if count[fruits[left]] == 0:
                del count[fruits[left]]
            left += 1
        best = max(best, i - left + 1)
    return best


def numSubarrayProductLessThanK(nums, k):       # 713
    if k <= 1:
        return 0
    prod, left, count = 1, 0, 0
    for i, x in enumerate(nums):
        prod *= x
        while prod >= k:
            prod //= nums[left]
            left += 1
        count += i - left + 1                   # all subarrays ENDING at i
    return count


def minOperations(nums, x):                     # 1658  = longest window with sum total-x
    target = sum(nums) - x
    if target < 0:
        return -1
    window, left, best = 0, 0, -1
    for i, v in enumerate(nums):
        window += v
        while window > target:
            window -= nums[left]
            left += 1
        if window == target:
            best = max(best, i - left + 1)
    return -1 if best == -1 else len(nums) - best


def longestSubarrayLimit(nums, limit):          # 1438  two monotonic deques
    maxdq, mindq, left, best = deque(), deque(), 0, 0
    for i, x in enumerate(nums):
        while maxdq and maxdq[-1] < x:
            maxdq.pop()
        maxdq.append(x)
        while mindq and mindq[-1] > x:
            mindq.pop()
        mindq.append(x)
        while maxdq[0] - mindq[0] > limit:
            if nums[left] == maxdq[0]:
                maxdq.popleft()
            if nums[left] == mindq[0]:
                mindq.popleft()
            left += 1
        best = max(best, i - left + 1)
    return best


def subarraysWithKDistinct(nums, k):            # 992  exactly(k) = atMost(k) - atMost(k-1)
    def at_most(k):
        count, left, total = {}, 0, 0
        for i, x in enumerate(nums):
            count[x] = count.get(x, 0) + 1
            while len(count) > k:
                count[nums[left]] -= 1
                if count[nums[left]] == 0:
                    del count[nums[left]]
                left += 1
            total += i - left + 1
        return total
    return at_most(k) - at_most(k - 1)


# =================== TWO POINTERS (BIDIRECTIONAL) ===================
def twoSumSorted(numbers, target):              # 167
    l, r = 0, len(numbers) - 1
    while l < r:
        s = numbers[l] + numbers[r]
        if s == target:
            return [l + 1, r + 1]
        if s < target:
            l += 1
        else:
            r -= 1
    return []


def maxArea(height):                            # 11
    l, r, best = 0, len(height) - 1, 0
    while l < r:
        best = max(best, (r - l) * min(height[l], height[r]))
        if height[l] < height[r]:               # move the SHORTER side
            l += 1
        else:
            r -= 1
    return best


def trap(height):                               # 42
    l, r = 0, len(height) - 1
    lmax = rmax = water = 0
    while l < r:
        if height[l] < height[r]:               # left side is the bottleneck
            lmax = max(lmax, height[l])
            water += lmax - height[l]
            l += 1
        else:
            rmax = max(rmax, height[r])
            water += rmax - height[r]
            r -= 1
    return water


def maxScoreSightseeingPair(values):            # 1014  (values[i]+i) + (values[j]-j)
    best_left, best = values[0], 0              # best_left = max(values[i] + i)
    for j in range(1, len(values)):
        best = max(best, best_left + values[j] - j)
        best_left = max(best_left, values[j] + j)
    return best


# =================== DECREASE BY 2 OR 3 ===================
def isMajorityElement(nums, target):            # 1150  binary search
    return bisect_right(nums, target) - bisect_left(nums, target) > len(nums) // 2


def majorityElement(nums):                      # 169  Boyer-Moore: cancel pairs of different
    candidate, count = None, 0
    for x in nums:
        if count == 0:
            candidate = x
        count += 1 if x == candidate else -1
    return candidate


def majorityElementII(nums):                    # 229  cancel triples, then verify
    c1 = c2 = None
    n1 = n2 = 0
    for x in nums:
        if x == c1:
            n1 += 1
        elif x == c2:
            n2 += 1
        elif n1 == 0:
            c1, n1 = x, 1
        elif n2 == 0:
            c2, n2 = x, 1
        else:
            n1 -= 1; n2 -= 1
    return [c for c in {c1, c2} if c is not None and nums.count(c) > len(nums) // 3]


# =================== STOCKS (state machine DP) ===================
def maxProfit_121(prices):                      # 1 transaction
    low, best = float("inf"), 0
    for p in prices:
        low = min(low, p)
        best = max(best, p - low)
    return best


def maxProfit_122(prices):                      # unlimited: take every up-move
    return sum(max(0, prices[i] - prices[i - 1]) for i in range(1, len(prices)))


def maxProfit_123(prices):                      # 2 transactions
    b1 = b2 = float("-inf")
    s1 = s2 = 0
    for p in prices:
        b1 = max(b1, -p)
        s1 = max(s1, b1 + p)
        b2 = max(b2, s1 - p)
        s2 = max(s2, b2 + p)
    return s2


def maxProfit_188(k, prices):                   # k transactions (generalize 123)
    buy = [float("-inf")] * (k + 1)
    sell = [0] * (k + 1)
    for p in prices:
        for j in range(1, k + 1):
            buy[j] = max(buy[j], sell[j - 1] - p)
            sell[j] = max(sell[j], buy[j] + p)
    return sell[k]


def maxProfit_309(prices):                      # cooldown
    hold, sold, rest = float("-inf"), 0, 0
    for p in prices:
        hold, sold, rest = max(hold, rest - p), hold + p, max(rest, sold)
    return max(sold, rest)


def maxProfit_714(prices, fee):                 # fee
    hold, cash = float("-inf"), 0
    for p in prices:
        hold = max(hold, cash - p)
        cash = max(cash, hold + p - fee)
    return cash


# =================== NUMBER PROBLEMS ===================
def romanToInt(s):                              # 13
    val = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i, c in enumerate(s):
        if i + 1 < len(s) and val[c] < val[s[i + 1]]:
            total -= val[c]                     # IV, IX, XC ... subtract
        else:
            total += val[c]
    return total


def intToRoman(num):                            # 12  greedy
    pairs = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
             (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = []
    for v, sym in pairs:
        q, num = divmod(num, v)
        out.append(sym * q)
    return "".join(out)


def isPalindrome(x):                            # 9  reverse half
    if x < 0 or (x % 10 == 0 and x != 0):
        return False
    rev = 0
    while x > rev:
        rev = rev * 10 + x % 10
        x //= 10
    return x == rev or x == rev // 10


def reverse(x):                                 # 7
    sign = -1 if x < 0 else 1
    x, rev = abs(x), 0
    while x:
        rev = rev * 10 + x % 10
        x //= 10
    rev *= sign
    return rev if -2**31 <= rev <= 2**31 - 1 else 0


def numberToWords(num):                         # 273  groups of 3 digits
    if num == 0:
        return "Zero"
    ones = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
            "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen",
            "Eighteen", "Nineteen"]
    tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]

    def three(n):                               # 0..999 -> list of words
        words = []
        if n >= 100:
            words += [ones[n // 100], "Hundred"]; n %= 100
        if n >= 20:
            words.append(tens[n // 10]); n %= 10
        if n:
            words.append(ones[n])
        return words

    words = []
    for scale, name in [(10**9, "Billion"), (10**6, "Million"), (1000, "Thousand"), (1, "")]:
        if num >= scale:
            words += three(num // scale) + ([name] if name else [])
            num %= scale
    return " ".join(words)


def consecutiveNumbersSum(n):                   # 829  n = k*a + k(k-1)/2, a >= 1
    count, k = 0, 1
    while k * (k + 1) // 2 <= n:
        if (n - k * (k - 1) // 2) % k == 0:
            count += 1
        k += 1
    return count


def countOrders(n):                             # 1359  ans(i) = ans(i-1) * i*(2i-1)
    ans = 1
    for i in range(2, n + 1):
        ans = ans * i * (2 * i - 1) % (10**9 + 7)
    return ans


if __name__ == "__main__":
    from tests import run
    run(globals())
