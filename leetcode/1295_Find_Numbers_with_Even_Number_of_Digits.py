class Solution:
    def findNumbers(self, nums: list[int]) -> int:
            count=0
            for i in range (len(nums)):
                n= nums[i]
                digits=0
                while(n>0):
                    digit= n % 10
                    digits= digits + 1
                    n= n // 10
                if digits % 2 == 0:
                    count = count + 1
            return count
               

               
