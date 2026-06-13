class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ''
        for s in strs:
            encoded += f'{len(s)}#{s}'
        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []
        num_str = ""
        parsing_number = True
        current_limit = 0
        current_str = ""

        for char in s:
            if parsing_number and char != '#':
                num_str += char
            elif parsing_number and char == '#':
                current_limit = int(num_str)
                if (current_limit == 0):
                    decoded.append(current_str)
                    continue
                num_str = ""
                parsing_number = False
            elif current_limit > 0:
                current_str += char
                current_limit -= 1
                if (current_limit == 0):
                    decoded.append(current_str)
                    parsing_number = True
                    current_str = ""


        return decoded

