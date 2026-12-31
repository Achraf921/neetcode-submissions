class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        # AND is commutative, hence we could just iterate over the whole arry
        # moreover, the largest number in there is right,
        # the bits past the highest bit where left and right agree never get flipped
        shifts = 0
        while left!=right:
            left = left >> 1
            right = right >> 1
            shifts+=1
        return right<<shifts

        # we pretty much get the LSB where they agree on, as this one is the only one that
        # won't change, and once we've isolted that big through left bitshifts
        # we shift it back up to its position
        # as all other bits on the way from left to right will be shifting
        

        