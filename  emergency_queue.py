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