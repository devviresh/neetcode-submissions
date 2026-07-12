class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res=defaultdict(list)
        for each in strs:
            count = [0] * 26
            for c in each:
                count[ord(c) - ord('a')] +=1
            res[tuple(count)].append(each)
        return list(res.values())


        