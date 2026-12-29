class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        data={}
        for i in strs:
            check = sorted(i)
            unique= "".join(check)
            if unique not in data:
                data[unique]=[]
            data[unique].append(i)
        return list(data.values())