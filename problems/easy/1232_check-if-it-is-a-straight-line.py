class Solution:
    def checkStraightLine(self, coordinates: list[list[int]]) -> bool:
        # Use first two points as the reference line
        x1, y1 = coordinates[0]
        x2, y2 = coordinates[1]
        # Compute the direction vector between them
        dx = x2 - x1
        dy = y2 - y1
        
        # Check all remaining points for collinearity using cross product
        for x, y in coordinates[2:]:
            # (dx)*(y - y1) == (dy)*(x - x1) implies points are collinear
            if dx * (y - y1) != dy * (x - x1):
                return False
        return True