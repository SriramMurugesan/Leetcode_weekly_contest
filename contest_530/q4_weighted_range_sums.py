class Solution:
    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:

        n = len(nums)
        size = int(sqrt(n)) + 1

        # Weighted array
        weighted = [(i + 1) * nums[i] for i in range(n)]
        # print(weighted)

        # Store sums of each block
        normal_blocks = [0] * size
        weighted_blocks = [0] * size

        # Build block sums
        for i in range(n):
            block = i // size

            normal_blocks[block] += nums[i]
            weighted_blocks[block] += weighted[i]
            # print(normal_blocks,weighted_blocks)
        # Function to calculate range sum
        def range_sum(arr, blocks, left, right):

            total = 0

            # Process the left partial block
            while left <= right and left % size != 0:
                total += arr[left]
                left += 1

            # Process complete blocks
            while left + size - 1 <= right:
                block = left // size
                total += blocks[block]
                left += size

            # Process the right partial block
            while left <= right:
                total += arr[left]
                left += 1

            return total
        # print(weighted_blocks,"======")
        # print(weighted,"===============")
        answer = []

        # Process queries
        for q in queries:

            if q[0] == 1:

                idx = q[1]
                val = q[2]

                diff = val - nums[idx]

                nums[idx] = val
                weighted[idx] = (idx + 1) * val

                block = idx // size

                normal_blocks[block] += diff
                weighted_blocks[block] += (idx + 1) * diff

            else:

                left = q[1]
                right = q[2]

                # Normal sum
                x = range_sum(
                    nums, normal_blocks, left, right
                )

                # Weighted sum
                y = range_sum(
                    weighted, weighted_blocks, left, right
                )

                # Required answer
                answer.append(y - left * x)

        return answer