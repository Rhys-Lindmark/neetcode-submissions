class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_anagram_to_list = {}
        for word in strs:
            sorted_list = sorted(word)
            sorted_word = "".join(sorted_list)
            if sorted_word in sorted_anagram_to_list:
                anagram_list = sorted_anagram_to_list[sorted_word]
                anagram_list.append(word)
            else:
                sorted_anagram_to_list[sorted_word] = [word]
            # print(sorted_anagram_to_list)
        return list(sorted_anagram_to_list.values())
            


    """
            for anagram_list in anagram_lists:
                anagram = anagram_list[0]
                if self.isAnagram(word, anagram):
                    anagram_list.append(word)
                    break
            else:
                anagram_lists.append([word])

        return anagram_lists
    
    def isAnagram(self, s: str, t: str) -> bool:
        s_count = {}
        t_count = {}
        if len(s) != len(t):
            return False
        else:
            for i in range (len(s)):
                s_count[s[i]] = s_count.get(s[i], 0) + 1
                t_count[t[i]] = t_count.get(t[i], 0) + 1
                
        return s_count == t_count"""