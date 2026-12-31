class Solution:
    def combine(self, n, k):
        ans = []

        def solve(start, path):
            if len(path) == k:
                ans.append(path[:])
                return

            for i in range(start, n + 1):
                path.append(i)

                solve(i + 1, path)

                path.pop()

        solve(1, [])

        return ans