class Solution:

    def encode(self, strs: List[str]) -> str:
        pieces = []

        for s in strs:
            pieces.append(str(len(s)) + '#' + s)
        return "".join(pieces)

    def decode(self, s: str) -> List[str]:
        decoded_strs = []

        start, i = 0, 0
        while i < len(s):
            if s[i] == '#':
                length = int(s[start:i])
                piece = s[i+1:i+1+length]
                decoded_strs.append(piece)
                start = i+1+length
                i = i+1+length
            else:
                i += 1
            
        return decoded_strs