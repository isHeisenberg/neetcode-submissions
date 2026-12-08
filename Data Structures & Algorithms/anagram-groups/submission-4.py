class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        words = defaultdict(list)

        for word in strs:
            sortedword = "".join(sorted(word))
            words[sortedword].append(word)
        
        res = []
        for word in words:
            res.append(words[word])

        return res