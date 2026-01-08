'''You are given an array arr[] of positive integers and an integer k. 
You have to count the number of subarrays that contain exactly k odd numbers.
Input: arr[] = [2, 5, 6, 9], k = 2
Output: 2
Explanation: There are 2 subarrays with 2 odds: [2, 5, 6, 9] and [5, 6, 9].'''
class Solution:
    def countSubarrays(self, arr, k):

        def atMost(k):
            left = 0
            odd = 0
            res = 0
            
            for right in range(len(arr)):
                if arr[right] % 2 != 0:
                    odd += 1
                while odd > k:
                    if arr[left] % 2 != 0:
                        odd -= 1
                    left += 1
                
                res += right - left + 1
            
            return res
        
        return atMost(k) - atMost(k - 1)
