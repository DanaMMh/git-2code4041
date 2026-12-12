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