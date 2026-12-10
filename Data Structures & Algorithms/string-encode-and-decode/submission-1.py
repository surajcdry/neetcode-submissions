class Solution:
    key = "#_#_#"

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return (self.key + "false")
        encoded_string = self.key.join(strs)
        return encoded_string
        

    def decode(self, s: str) -> List[str]:
        if s == (self.key + "false"):
            return []
        decoded_string = s.split(self.key)
        return decoded_string