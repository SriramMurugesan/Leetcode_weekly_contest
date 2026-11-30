class Solution:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        n = len(positions)

        # Prefix DP: normal billboards only
        prefix = [0] * (n + 1)

        j = 0

        for i in range(n):
            # Find compatible previous cities
            while j < n and positions[j] <= positions[i] - gap:
                j += 1

            # j is the count of compatible previous cities
            prefix[i + 1] = max(
                prefix[i],
                revenue[i] + prefix[j]
            )

        # Suffix DP: normal billboards only
        suffix = [0] * (n + 1)

        j = n

        for i in range(n - 1, -1, -1):
            # Find compatible next cities
            while j > i and positions[j - 1] >= positions[i] + gap:
                j -= 1

            suffix[i] = max(
                suffix[i + 1],
                revenue[i] + suffix[j]
            )

        # No digital billboard
        answer = prefix[n]

        # Try each city as digital billboard
        left = 0
        right = 0

        for i in range(n):

            # Find compatible normal cities on left
            while left < n and positions[left] <= positions[i] - 2 * gap:
                left += 1

            # Find compatible normal cities on right
            while right < n and positions[right] < positions[i] + 2 * gap:
                right += 1

            total = (
                prefix[left]
                + boost * revenue[i]
                + suffix[right]
            )

            answer = max(answer, total)

        return answer