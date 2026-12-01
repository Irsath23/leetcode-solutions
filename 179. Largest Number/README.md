# 179. Largest Number

### Difficulty: Medium

## Description
Given a list of non-negative integers nums, arrange them such that they form the largest number and return it.

Since the result may be very large, so you need to return a string instead of an integer.

 
Example 1:


Input: nums = [10,2]
Output: "210"


Example 2:


Input: nums = [3,30,34,5,9]
Output: "9534330"


 
Constraints:


	1 <= nums.length <= 100
	0 <= nums[i] <= 109

## Submission Details
- **Status**: Accepted
- **Runtime**: 3
- **Memory**: 19052000
- **Language**: python3

## Code
```python3
class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        nums = list(map(str, nums))
        def compare(a, b):
            if a + b > b + a:
                return -1
            if a + b < b + a:
                return 1
            return 0
        nums.sort(key=cmp_to_key(compare))
        result = ''.join(nums)
        return '0' if result[0] == '0' else result
        
```
