import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned_str: str = ""
        cleaned_str = "".join(re.findall("[a-zA-Z0-9]", s)).lower()

        for i in range (len(cleaned_str)):
            
            print (cleaned_str[i], cleaned_str[(len(cleaned_str)-1)-i])
            if cleaned_str[i] != cleaned_str[(len(cleaned_str)-1)-i]:
                return False
        return True