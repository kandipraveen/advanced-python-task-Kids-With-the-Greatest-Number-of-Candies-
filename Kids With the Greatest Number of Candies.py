class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        max_candy=max(candies)
        b=[]
        for i in candies:
            b.append(i+extraCandies>=max_candy)
        return b
