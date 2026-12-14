"""IK Arrays Floater — PRACTICE. Write each function, then run:  python practice.py
⬜ = not started, ✅ = pass, ❌ = fail (shows the failing input).
Order = priority. Stuck > 15 min? Read README.md for the pattern, THEN solutions.py.
"""
from bisect import bisect_left, bisect_right
from collections import Counter, deque

# =================== PREFIX SUM ===================
def subarraySum(nums, k):   # LC 560
    raise NotImplementedError


def subarraysDivByK(nums, k):   # LC 974
    raise NotImplementedError


def findMaxLength(nums):   # LC 525
    raise NotImplementedError


def checkSubarraySum(nums, k):   # LC 523
    raise NotImplementedError


def maxSubArrayLen(nums, k):   # LC 325
    raise NotImplementedError


def numOfSubarraysOddSum(arr):   # LC 1524
    raise NotImplementedError


# =================== FIXED SLIDING WINDOW ===================
def findMaxAverage(nums, k):   # LC 643
    raise NotImplementedError


def maxSatisfied(customers, grumpy, minutes):   # LC 1052
    raise NotImplementedError


def maxVowels(s, k):   # LC 1456
    raise NotImplementedError


def checkInclusion(s1, s2):   # LC 567
    raise NotImplementedError


def maxSlidingWindow(nums, k):   # LC 239
    raise NotImplementedError


# =================== VARIABLE SLIDING WINDOW ===================
def lengthOfLongestSubstring(s):   # LC 3
    raise NotImplementedError


def totalFruit(fruits):   # LC 904
    raise NotImplementedError


def numSubarrayProductLessThanK(nums, k):   # LC 713
    raise NotImplementedError


def minOperations(nums, x):   # LC 1658
    raise NotImplementedError


def longestSubarrayLimit(nums, limit):   # LC 1438
    raise NotImplementedError


def subarraysWithKDistinct(nums, k):   # LC 992
    raise NotImplementedError


# =================== TWO POINTERS (BIDIRECTIONAL) ===================
def twoSumSorted(numbers, target):   # LC 167
    raise NotImplementedError


def maxArea(height):   # LC 11
    raise NotImplementedError


def trap(height):   # LC 42
    raise NotImplementedError


def maxScoreSightseeingPair(values):   # LC 1014
    raise NotImplementedError


# =================== DECREASE BY 2 OR 3 ===================
def isMajorityElement(nums, target):   # LC 1150
    raise NotImplementedError


def majorityElement(nums):   # LC 169
    raise NotImplementedError


def majorityElementII(nums):   # LC 229
    raise NotImplementedError


# =================== STOCKS (state machine DP) ===================
def maxProfit_121(prices):   # LC 1
    raise NotImplementedError


def maxProfit_122(prices):
    raise NotImplementedError


def maxProfit_123(prices):   # LC 2
    raise NotImplementedError


def maxProfit_188(k, prices):
    raise NotImplementedError


def maxProfit_309(prices):
    raise NotImplementedError


def maxProfit_714(prices, fee):
    raise NotImplementedError


# =================== NUMBER PROBLEMS ===================
def romanToInt(s):   # LC 13
    raise NotImplementedError


def intToRoman(num):   # LC 12
    raise NotImplementedError


def isPalindrome(x):   # LC 9
    raise NotImplementedError


def reverse(x):   # LC 7
    raise NotImplementedError


def numberToWords(num):   # LC 273
    raise NotImplementedError


def consecutiveNumbersSum(n):   # LC 829
    raise NotImplementedError


def countOrders(n):   # LC 1359
    raise NotImplementedError


if __name__ == "__main__":
    from tests import run
    run(globals())
