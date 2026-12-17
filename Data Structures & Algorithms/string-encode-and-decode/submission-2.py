class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = "".join(f"{len(str)}#{str}" for str in strs)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_string = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            slen = int(s[i:j])
            i = j + 1
            j = i + slen
            st = s[i:j]
            decoded_string.append(st)
            i = j
        
        return decoded_string