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

    def add_patient(self, name, severity):

        # Handle duplicate patients
        if name in self.patient_lookup:

            index = self.patient_lookup[name]

            old_severity = self.heap[index].severity

            self.heap[index].severity = severity

            if severity > old_severity:
                self.bubble_up(index)

            elif severity < old_severity:
                self.bubble_down(index)

            print(f"Updated {name} severity to {severity}")

            return

        patient = Patient(name, severity)

        self.heap.append(patient)

        index = len(self.heap) - 1

        self.patient_lookup[name] = index

        self.bubble_up(index)

        print(f"Added {name} ({severity})")

    def treat_next_patient(self):

        if not self.heap:
            print("No patients waiting.")
            return

        highest_priority = self.heap[0]

        last_patient = self.heap.pop()

        del self.patient_lookup[highest_priority.name]

        if self.heap:

            self.heap[0] = last_patient
            self.patient_lookup[last_patient.name] = 0

            self.bubble_down(0)

        print(f"Treating: {highest_priority}")

    def peek(self):

        if not self.heap:
            return None

        return self.heap[0]

    def display_queue(self):

        if not self.heap:
            print("Queue is empty.")
            return

        print("\nCurrent Queue:")

        for patient in self.heap:
            print(patient)

        print()

er = EmergencyRoomPriorityQueue()

er.add_patient("Alex", 10)
er.add_patient("Jordan", 7)
er.add_patient("Sam", 4)

er.display_queue()

# Duplicate update
er.add_patient("Alex", 15)

er.display_queue()

er.treat_next_patient()

er.display_queue()

