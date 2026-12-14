class Solution:
    def convert(self, s: str, numRows: int) -> str:
        # 1 2 3 4 3 2 1 2 3 4 3 2 1 2 3 4 3 2 1
        reverse = True

        zigzag = [[] for _ in range(numRows)]

        i = 0
        for c in s:
            zigzag[i].append(c)
            if i == 0 or i == numRows - 1:
                reverse = not reverse
            
            i = (i - 1) if reverse else (i + 1)
        
        return ''.join(
            [''.join(row) for row in zigzag]
        )