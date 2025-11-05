class Container:
    """
    A container of integers that should support
    addition, removal, and search for the median integer
    """
    def __init__(self):
        self.values = []

    def add(self, value: int) -> None:
        """
        Adds the specified value to the container

        :param value: int
        """
        self.values.append(value)
        print(f"{value} has been added successfully")

    def delete(self, value: int) -> bool:
        """
        Attempts to delete one item of the specified value from the container

        :param value: int
        :return: True, if the value has been deleted, or
                 False, otherwise.
        """
        # TODO: implement this method
        if value in self.values:
            self.values.pop(value)
            print(f"{value} has been deleted from the container")
        else:
            return False

    def get_median(self) -> int:
        """
        Finds the container's median integer value, which is
        the middle integer when the all integers are sorted in order.
        If the sorted array has an even length,
        the leftmost integer between the two middle
        integers should be considered as the median.

        :return: The median if the array is not empty, or
        :raise:  a runtime exception, otherwise.
        """
        # TODO: implement this method
        from statistics import median
        if self.values is not None:
            print(self.values)
            med = median(self.values)
            return int(med)
        else:
            return 0


cont = Container()
for _ in range(20):
    cont.add(42)
for i in range(30):
    cont.add(i)
for _ in range(50):
    cont.add(130)

print(cont.get_median())
