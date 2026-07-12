class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s=set()
        for each in nums:
            if each in s:
                return True
            s.add(each)
        return False
        