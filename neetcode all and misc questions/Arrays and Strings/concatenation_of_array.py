class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        """
        1) initialize an array that is twice the size as the original
        2) since we want the same elements in the original array to be added onto the end of the array,
        you can just map the indices of i to i + n
        [1,2,3,4]
        if you want to create [1,2,3,4,1,2,3,4],
        start with [0,0,0,0,0,0,0,0]
        at i, you set i = 0 to 1 AND i + len(nums) also to 1, which would be index 4
        [1,0,0,0,1,0,0,0]
        then 2, and 5
        [1,2,0,0,1,2,0,0],
        etc

        O(N) Time
        O(1) Space
        """
        arr = [0] * len(nums) * 2
        for i in range(len(nums)):
            arr[i] = nums[i]
            arr[i+len(nums)] = nums[i]
        return arr