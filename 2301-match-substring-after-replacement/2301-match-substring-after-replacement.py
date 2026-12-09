class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        m = len(sub)
        base = {}

        # Python integers act as arbitrary-length bitsets
        for j, c in enumerate(sub):
            base[c] = base.get(c, 0) | (1 << j)

        mask = base.copy()
        for old, new in mappings:
            mask[new] = mask.get(new, 0) | base.get(old, 0)

        state = 0
        target = 1 << (m - 1)
        for c in s:
            state = ((state << 1) | 1) & mask.get(c, 0)
            if state & target:
                return True
        return False