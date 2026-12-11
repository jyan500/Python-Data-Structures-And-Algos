class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        res = []
        for i in range(len(matrix[0])):
            inner = []
            for j in range(len(matrix)):
                # search by column first, then each row
                inner.append(matrix[j][i])
            res.append(inner)
        return res
