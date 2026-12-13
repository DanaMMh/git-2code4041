class Patient:
    def __init__(self, name, severity):
        self.name = name
        self.severity = severity

    def __str__(self):
        return f"{self.name} ({self.severity})"
class EmergencyRoomPriorityQueue:

    def __init__(self):
        self.heap = []

        # Maps patient name -> heap index
        self.patient_lookup = {}

    def swap(self, i, j):

        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

        self.patient_lookup[self.heap[i].name] = i
        self.patient_lookup[self.heap[j].name] = j

    # Restores heap order after inserting a patient
    def bubble_up(self, index):

        while index > 0:

            # Calculate parent node position
            parent = (index - 1) // 2

            if self.heap[index].severity > self.heap[parent].severity:

                self.swap(index, parent)
                index = parent

            else:
                break

    def bubble_down(self, index):

        size = len(self.heap)

        while True:

            largest = index

            left = 2 * index + 1
            right = 2 * index + 2

            if (
                left < size and
                self.heap[left].severity >
                self.heap[largest].severity
            ):
                largest = left

            if (
                right < size and
                self.heap[right].severity >
                self.heap[largest].severity
            ):
                largest = right

            if largest == index:
                break

            self.swap(index, largest)
            index = largest