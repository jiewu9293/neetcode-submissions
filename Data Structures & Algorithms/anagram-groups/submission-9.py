class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for word in strs:
            count = [0] * 26

            for s in word:
                count[ord(s) - ord("s")] += 1
            groups[tuple(count)].append(word)

        return list(groups.values())