class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        from collections import Counter
        cnt = Counter(arr)
        distinct = [s for s in arr if cnt[s] == 1]
        return distinct[k-1] if k <= len(distinct) else ""