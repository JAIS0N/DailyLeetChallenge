class Solution:
    def maxProduct(self, nums: list[int]) -> int:

        # Maximum and minimum products ending
        # at the first index.
        currentMax = nums[0]
        currentMin = nums[0]

        # Maximum product found anywhere in the array.
        maxProduct = nums[0]

        # Process the remaining elements.
        for i in range(1, len(nums)):

            num = nums[i]

            # Find the maximum product ending here.
            # Either start fresh or extend a previous subarray.
            newMax = max(
                num,
                currentMax * num,
                currentMin * num
            )

            # Track the minimum because a negative product
            # may become a maximum after another negative.
            newMin = min(
                num,
                currentMax * num,
                currentMin * num
            )

            # Update both states after calculating them.
            currentMax = newMax
            currentMin = newMin

            # Update the overall maximum product.
            maxProduct = max(maxProduct, currentMax)

        return maxProduct