# Use two pointers to compare alphanumeric characters, ignoring case.
# Time: O(n), Space: O(1).

class Solution:
    def isPalindrome(self, s: str) -> bool:
        leftpos = 0
        rightpos = len(s)-1
        while leftpos < rightpos:
            if not s[leftpos].isalnum():
                leftpos += 1
                continue
            if not s[rightpos].isalnum():
                rightpos -= 1
                continue
            if s[leftpos].lower() == s[rightpos].lower():
                leftpos += 1
                rightpos -= 1
            else:
                return False
        return True
