class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str: str = ""
        for string in strs:
            encoded_str += str(len(string)) + "#" + string
        return encoded_str


    def decode(self, s: str) -> List[str]:

        decoded_list: List[str] = []
        cur_index = 0

        while cur_index != len(s):
            word_len_len: int
            first_index = cur_index
            while s[cur_index+1] != "#":
                cur_index += 1
            
            word_len = int(s[first_index:cur_index + 1])
            
            
            word = s[cur_index+2:cur_index+word_len+2]
            decoded_list.append(word)
            cur_index += word_len + 2
        
        return decoded_list
        
