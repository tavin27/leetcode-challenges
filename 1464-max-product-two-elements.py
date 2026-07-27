# 1464. Maximum Product of Two Elements in an Array
# Link: https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/

class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        primeiro_maior = 0
        segundo_maior = 0

        for num in nums:
            if num > primeiro_maior:
                segundo_maior = primeiro_maior
                primeiro_maior = num
            elif num > segundo_maior:
                segundo_maior = num

        return (primeiro_maior - 1) * (segundo_maior - 1)
