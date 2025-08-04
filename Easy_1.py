'''
Given an array of integers nums and an integer target, 
return indices of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, 
and you may not use the same element twice.

You can return the answer in any order.
'''

#Example 1 O(n^2)
# This solution uses a brute force approach with O(n^2) time complexity.
# It checks every pair of numbers to find the two that add up to the target.
class Solution(object):
    def __init__(self, nums, target):
        self.nums = nums
        self.target = target
        
    def twoSum(self):
        for i in range(len(self.nums)):
            for j in range(i + 1, len(self.nums)):
                if self.nums[i] + self.nums[j] == self.target:
                    return [i, j]
    
    def __str__(self):
        return str(self.twoSum())

# Tests 
nums_1 = [2,7,11,15]
target_1 = 9

test1 = Solution(nums_1,target_1)
string_test1 = str(test1)
print(string_test1)

nums_2 = [2,15,11,7]

test_2 = Solution(nums_2, target_1)
string_test2 = str(test_2)
print(string_test2)

nums_3 = [3,2,4] 
target_2 = 6

test_3 = Solution(nums_3, target_2)
String_test3 = str(test_3)
print(String_test3)

# Example usage:
nums = [2, 7, 11, 15]
target = 9
solution = Solution(nums, target)
print(solution.twoSum())  # Output: [0, 1]

# _______________________________________________________________

#Example 2 O(n)
# This solution uses a hash map to achieve O(n) time complexity.
# It stores the indices of the numbers in a dictionary and checks for the necessary_num_to_target.
class Solution(object):
    def twoSum(self, nums, target):
        seen = {}  # Create an empty dictionary to store numbers and their indices.
        for i, num in enumerate(nums):  # Loop through the list, getting both index (i) and value (num).
            num_to_target = target - num   # Calculate the number needed to reach the target with the current num.
            if num_to_target in seen:      # If the num_to_target has already been seen in the list...
                return [seen[num_to_target], i]  # ...return the indices of the num_to_target and the current number.
            seen[num] = i  # Otherwise, store the current number and its index in the dictionary.
