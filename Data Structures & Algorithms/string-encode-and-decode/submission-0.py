class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        
        sizes = []
        enc = ""

        for s in strs: # append each size
            sizes.append(len(s))
        for sz in sizes: # form string
            enc += str(sz) # size
            enc += ','
        enc += '#'
        for s in strs:
            enc += s; # every word

        return enc # "1,2,3#ahibye"

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        
        i = 0
        strs = []
        sizes = []
        while s[i] != '#':
            cur = ""
            while s[i] != ',':
                cur += s[i]
                i += 1
            sizes.append(int(cur))
            i += 1
        
        i += 1
        for sz in sizes:
            strs.append(s[i : i+sz])
            i += sz

        return strs
