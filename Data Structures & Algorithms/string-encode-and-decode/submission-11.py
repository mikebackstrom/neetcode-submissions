class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for word in strs:
            encoded_string += str(len(word)) + "#" + word
        return encoded_string

    def decode(self, s: str) -> List[str]:
        start = 0
        begin = 0
        length = 0

        decoded_strs = []
        while True:
            start = s.find("#", begin)

            if start == -1:
                return decoded_strs

            length = int(s[begin:start])
            begin = start + 1

            decoded_strs.append(s[begin:begin + length])
            
            begin = begin + length