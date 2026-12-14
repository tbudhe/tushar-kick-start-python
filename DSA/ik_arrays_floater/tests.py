"""Shared test cases. Run: python practice.py  (or python solutions.py)"""
TESTS = {
    # ---------- Prefix sum ----------
    "subarraySum":            [(([1,1,1],2),2), (([1,2,3],3),2), (([1,-1,0],0),3)],
    "subarraysDivByK":        [(([4,5,0,-2,-3,1],5),7), (([5],9),0)],
    "findMaxLength":          [(([0,1],),2), (([0,1,0],),2), (([0,0,1,0,0,0,1,1],),6)],
    "checkSubarraySum":       [(([23,2,4,6,7],6),True), (([23,2,6,4,7],13),False), (([0,0],1),True), (([5,0,0,0],3),True), (([1,0],2),False)],
    "maxSubArrayLen":         [(([1,-1,5,-2,3],3),4), (([-2,-1,2,1],1),2)],
    "numOfSubarraysOddSum":   [(([1,3,5],),4), (([2,4,6],),0), (([1,2,3,4,5,6,7],),16)],
    # ---------- Fixed sliding window ----------
    "findMaxAverage":         [(([1,12,-5,-6,50,3],4),12.75), (([5],1),5.0)],
    "maxSatisfied":           [(([1,0,1,2,1,1,7,5],[0,1,0,1,0,1,0,1],3),16), (([1],[0],1),1)],
    "maxVowels":              [(("abciiidef",3),3), (("aeiou",2),2), (("leetcode",3),2)],
    "checkInclusion":         [(("ab","eidbaooo"),True), (("ab","eidboaoo"),False), (("abc","ab"),False)],
    "maxSlidingWindow":       [(([1,3,-1,-3,5,3,6,7],3),[3,3,5,5,6,7]), (([1],1),[1])],
    # ---------- Variable sliding window ----------
    "lengthOfLongestSubstring": [(("abcabcbb",),3), (("bbbbb",),1), (("pwwkew",),3), (("",),0)],
    "totalFruit":             [(([1,2,1],),3), (([0,1,2,2],),3), (([1,2,3,2,2],),4), (([3,3,3,1,2,1,1,2,3,3,4],),5)],
    "numSubarrayProductLessThanK": [(([10,5,2,6],100),8), (([1,2,3],0),0)],
    "minOperations":          [(([1,1,4,2,3],5),2), (([5,6,7,8,9],4),-1), (([3,2,20,1,1,3],10),5)],
    "longestSubarrayLimit":   [(([8,2,4,7],4),2), (([10,1,2,4,7,2],5),4), (([4,2,2,2,4,4,2,2],0),3)],
    "subarraysWithKDistinct": [(([1,2,1,2,3],2),7), (([1,2,1,3,4],3),3)],
    # ---------- Two pointers (bidirectional) ----------
    "twoSumSorted":           [(([2,7,11,15],9),[1,2]), (([2,3,4],6),[1,3]), (([-1,0],-1),[1,2])],
    "maxArea":                [(([1,8,6,2,5,4,8,3,7],),49), (([1,1],),1)],
    "trap":                   [(([0,1,0,2,1,0,1,3,2,1,2,1],),6), (([4,2,0,3,2,5],),9)],
    "maxScoreSightseeingPair":[(([8,1,5,2,6],),11), (([1,2],),2)],
    # ---------- Decrease by 2 or 3 ----------
    "isMajorityElement":      [(([2,4,5,5,5,5,5,6,6],5),True), (([10,100,101,101],101),False)],
    "majorityElement":        [(([3,2,3],),3), (([2,2,1,1,1,2,2],),2)],
    "majorityElementII":      [(([3,2,3],),[3]), (([1],),[1]), (([1,2],),[1,2])],
    # ---------- Stocks ----------
    "maxProfit_121":          [(([7,1,5,3,6,4],),5), (([7,6,4,3,1],),0)],
    "maxProfit_122":          [(([7,1,5,3,6,4],),7), (([1,2,3,4,5],),4)],
    "maxProfit_123":          [(([3,3,5,0,0,3,1,4],),6), (([1,2,3,4,5],),4), (([7,6,4,3,1],),0)],
    "maxProfit_188":          [((2,[2,4,1]),2), ((2,[3,2,6,5,0,3]),7)],
    "maxProfit_309":          [(([1,2,3,0,2],),3), (([1],),0)],
    "maxProfit_714":          [(([1,3,2,8,4,9],2),8), (([1,3,7,5,10,3],3),6)],
    # ---------- Number problems ----------
    "romanToInt":             [(("III",),3), (("LVIII",),58), (("MCMXCIV",),1994)],
    "intToRoman":             [((3,),"III"), ((58,),"LVIII"), ((1994,),"MCMXCIV")],
    "isPalindrome":           [((121,),True), ((-121,),False), ((10,),False)],
    "reverse":                [((123,),321), ((-123,),-321), ((120,),21), ((1534236469,),0)],
    "numberToWords":          [((123,),"One Hundred Twenty Three"), ((12345,),"Twelve Thousand Three Hundred Forty Five"),
                               ((1234567,),"One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"), ((0,),"Zero")],
    "consecutiveNumbersSum":  [((5,),2), ((9,),3), ((15,),4)],
    "countOrders":            [((1,),1), ((2,),6), ((3,),90)],
}

UNORDERED = {"majorityElementII"}


def run(namespace):
    passed = todo = failed = 0
    for name, cases in TESTS.items():
        fn = namespace.get(name)
        if fn is None:
            continue
        status = "PASS"
        for args, expected in cases:
            try:
                got = fn(*[a.copy() if isinstance(a, list) else a for a in args])
            except NotImplementedError:
                status = "TODO"; break
            except Exception as e:
                status = f"FAIL  {args} -> {type(e).__name__}: {e}"; break
            if name in UNORDERED and isinstance(got, list):
                got = sorted(got)
            ok = abs(got - expected) < 1e-5 if isinstance(expected, float) else got == expected
            if not ok:
                status = f"FAIL  {args} -> got {got}, expected {expected}"; break
        if status == "PASS": passed += 1
        elif status == "TODO": todo += 1
        else: failed += 1
        icon = {"PASS": "✅", "TODO": "⬜"}.get(status, "❌")
        print(f"{icon} {name:30s} {'' if status in ('PASS','TODO') else status}")
    print(f"\n{passed} passed, {failed} failed, {todo} todo")
