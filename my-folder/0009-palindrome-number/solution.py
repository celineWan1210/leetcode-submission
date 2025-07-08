class Solution(object):
    def isPalindrome(self, x):
       
        l = str(x)
        revers_l = l[::-1]

        if (l == revers_l):
            return True
        else:
            return False
