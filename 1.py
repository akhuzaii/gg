# Session Notes - Classes and Objects in Python
# A class name usually starts with a capital letter.
# A class is like a blueprint for creating objects.

class Point:
    def __init__(self, x, y):
        """
        Create a Point object using x and y coordinates.

        x: horizontal coordinate
        y: vertical coordinate
        """
        self.x = x
        self.y = y

    def __str__(self):
        """
        This controls how the point is printed for the user.
        """
        return f"Point({self.x}, {self.y})"

    def __repr__(self):
        """
        This controls how the point appears inside lists.
        """
        return self.__str__()

    def distance_to_origin(self):
        """
        Find the distance from this point to the origin (0, 0).
        Formula: square root of x^2 + y^2
        """
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def distance_to_other(self, other):
        """
        Find the distance between this point and another point.
        """
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5

    def __lt__(self, other):
        """
        This allows Python to compare two Point objects using <.
        I compare points based on their distance from the origin.
        """
        if isinstance(other, (int, float)):
            return self.x < other

        return self.distance_to_origin() < other.distance_to_origin()

    def __eq__(self, other):
        """
        This checks if two points are equal.
        """
        if isinstance(other, Point):
            return self.x == other.x and self.y == other.y

        if isinstance(other, (int, float)):
            return self.x == other

        return False

    def __mul__(self, other):
        """
        This allows multiplication between a Point and an integer.
        Example: Point(2, 3) * 2 gives Point(4, 6)
        """
        if isinstance(other, int):
            return Point(self.x * other, self.y * other)

        raise TypeError("Point can only be multiplied by an integer")


if __name__ == "__main__":
    # Creating Point objects
    point_a = Point(2, 3)
    point_b = Point(5, 7)

    print("Point A coordinates:", point_a.x, point_a.y)
    print("Point B coordinates:", point_b.x, point_b.y)

    # Printing a point object
    print("Point A:", point_a)

    # Testing distance to origin
    point_c = Point(6, 8)
    print("Distance from point C to origin:", point_c.distance_to_origin())

    point_d = Point(10, 4)
    print("Distance from point D to origin:", point_d.distance_to_origin())

    # Storing points inside a list
    points = [
        point_a,
        point_b,
        point_c,
        point_d,
        Point(-3, 5),
        Point(-6, -2)
    ]

    print("X coordinate of the fifth point:", points[4].x)

    print("Points before sorting:")
    print(points)

    # Sorting works because we defined __lt__
    points.sort()

    print("Points after sorting by distance to origin:")
    print(points)

    # Testing distance between two points
    distance = Point(4, 4).distance_to_other(Point(4, 9))
    print("Distance between the two points:", distance)

    # Testing multiplication
    multiplied_point = point_b * 3
    print("Point B multiplied by 3:", multiplied_point)