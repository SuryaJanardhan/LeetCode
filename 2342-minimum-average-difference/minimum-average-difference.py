class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        pre = [0]*n
        suf = [0]*n
        csum = 0

        if n == 1:
            return 0

        for i in range(n):
            csum += nums[i]
            pre[i] = floor(csum/(i+1))
            
        csum = 0
            
        for i in range(n,0,-1):
            csum += nums[i-1]
            suf[i-1] = floor(csum/(n-i+1))

        ans = 10**5
        res = -1

        for i in range(n-1):
            if ans > abs(pre[i]-suf[i+1]):
                ans = abs(pre[i]-suf[i+1])
                res = i

        return res if ans <= pre[-1] else n-1


