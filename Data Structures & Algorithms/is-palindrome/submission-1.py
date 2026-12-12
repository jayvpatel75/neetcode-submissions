class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(c.lower() for c in s if c.isalnum())
        rev_s = s[::-1]

        if s == rev_s:
            return True
        else:
            return False