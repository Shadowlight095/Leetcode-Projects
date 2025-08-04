''' Given an integer x, return true if x is a palindrome, and false otherwise.'''

class Solutions(object):
    def isPalindrome(self, x):
        str_x = str(x)
        return str_x == str_x[::-1]
    

test_1 = Solutions()
print(test_1.isPalindrome(121))

test_2 = Solutions()
print(test_2.isPalindrome(-121))

test_3 = Solutions()
print(test_3.isPalindrome(102))
