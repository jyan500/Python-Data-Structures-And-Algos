class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        """
        move from index i to index j
        canJump = i + minJump <= j <= min(i + maxJump, len(s) - 1) and s[j] == "0"
        memoization O(M*N)
        Needs to optimize to use BFS for O(N) time and space
        """ 
        # N = len(s)
        # memo = {}
        # def search(i):
        #     if i == N - 1:
        #         return True
        #     if i in memo:
        #         return memo[i]
        #     for k in range(minJump, maxJump+1):
        #         j = i + k
        #         canJump = i + minJump <= j <= min(i + maxJump, len(s) - 1) and s[j] == "0"
        #         if canJump and search(j):
        #             memo[i] = True
        #             return True
        #     memo[i] = False
        #     return False
        # return search(0)

        # starting position at 0 
        q, farthest = deque([0]), 0

        # continue making jumps until queue is empty
        while q:
            i = q.popleft()
            # start must be one greater than the farthest jump we've already made
            start = max(i + minJump, farthest + 1)
            # we bound the furthest we can jump with the string length boundary
            for j in range(start, min(i + maxJump + 1, len(s))):
                if s[j] == "0":
                    q.append(j)
                    if j == len(s) - 1:
                        return True
            # update the farthest reached
            farthest = i + maxJump

        return False

            

       