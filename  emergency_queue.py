
"""
Emergency Room Priority Queue
 
A max-heap where the patient with the highest severity is always treated first.
A dictionary maps each patient's name to their position in the heap, so a
patient's severity can be updated without searching the whole heap.
 
Data structure: binary max-heap stored in a list, plus a name -> index dictionary
Add / update:   O(log n)
Treat next:     O(log n)
Peek:           O(1)
 
Heap index rules (0-based):
    parent of i      = (i - 1) // 2
    left child of i  = 2 * i + 1
    right child of i = 2 * i + 2
"""
 
import contextlib
import io
import random

class Patient:
    def __init__(self, name, severity):
        self.name = name
        self.severity = severity   # higher number = more urgent
 
    def __str__(self):
        return f"{self.name} ({self.severity})"
 
 
class EmergencyRoomPriorityQueue:
 
    def __init__(self):
        # The heap, stored as a list. heap[0] is always the most severe patient.
        self.heap = []
 
        # Maps patient name -> current heap index. This gives O(1) lookup, so
        # updating an existing patient does not require scanning the list.
        self.patient_lookup = {}
 
    def swap(self, i, j):
        """Swap two patients and keep the lookup dictionary in sync."""
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
 
        # The lookup must be updated every time a patient moves, or it would
        # point to wrong position.
        self.patient_lookup[self.heap[i].name] = i
        self.patient_lookup[self.heap[j].name] = j
 
    def bubble_up(self, index):
        """
        Restore heap order upward from `index`.
        Used after inserting at the bottom or after increasing a severity.
        Moves up at most one level per swap, so at most log n swaps: O(log n).
        """
        while index > 0:
 
            parent = (index - 1) // 2
 
            # Max-heap rule: a parent must be at least as severe as its children.
            if self.heap[index].severity > self.heap[parent].severity:
                self.swap(index, parent)
                index = parent
            else:
                break   # heap property holds, so stop early
 
    def bubble_down(self, index):
        """
        Restore heap order downward from `index`.
        Used after the root is replaced or after decreasing a severity.
        Moves down at most one level per swap: O(log n).
        """
        size = len(self.heap)
 
        while True:
 
            largest = index          # assume the current node is the largest
            left = 2 * index + 1
            right = 2 * index + 2
 
            # The `< size` checks make sure the child exists before reading it.
            if left < size and self.heap[left].severity > self.heap[largest].severity:
                largest = left
 
            if right < size and self.heap[right].severity > self.heap[largest].severity:
                largest = right
 
            # Neither child is more severe, so the node is in the right place.
            if largest == index:
                break
 
            # Swap with the MORE severe child, then keep going from there.
            self.swap(index, largest)
            index = largest
 
    def add_patient(self, name, severity):
        """
        Add a new patient, or update the severity if the name is already queued.
        """
        # Duplicate name: update in place instead of adding a second entry.
        if name in self.patient_lookup:
 
            index = self.patient_lookup[name]
            old_severity = self.heap[index].severity
            self.heap[index].severity = severity
 
            # Severity went up: the patient may need to move toward the root.
            if severity > old_severity:
                self.bubble_up(index)
 
            # Severity went down: the patient may need to move toward the leaves.
            elif severity < old_severity:
                self.bubble_down(index)
 
            print(f"Updated {name} severity to {severity}")
            return
 
        # New patient: put them at the end, then bubble up into place.
        patient = Patient(name, severity)
        self.heap.append(patient)
 
        index = len(self.heap) - 1
        self.patient_lookup[name] = index
 
        self.bubble_up(index)
 
        print(f"Added {name} ({severity})")
 
    def treat_next_patient(self):
        """Remove the most severe patient (the root of the heap) and print who was treated."""
        if not self.heap:
            print("No patients waiting.")
            return
 
        highest_priority = self.heap[0]
 
        # Take the last patient out of the list (O(1)). They will fill the
        # root's spot so the heap stays a complete tree with no gaps.
        last_patient = self.heap.pop()
 
        del self.patient_lookup[highest_priority.name]
 
        # If the treated patient was the only one, the heap is now empty and
        # there is nothing to move.
        if self.heap:
            self.heap[0] = last_patient
            self.patient_lookup[last_patient.name] = 0
 
            # The last patient is probably less severe than the root's
            # children, so push them down to their correct position.
            self.bubble_down(0)
 
        print(f"Treating: {highest_priority}")
 
    def peek(self):
        """Look at the most severe patient without removing them: O(1)."""
        if not self.heap:
            return None
        return self.heap[0]
 
    def display_queue(self):
        """
        Print the heap in array order. This is NOT sorted by severity: only the
        first patient is guaranteed to be the most severe.
        """
        if not self.heap:
            print("Queue is empty.")
            return
 
        print("\nCurrent Queue:")
        for patient in self.heap:
            print(patient)
        print()



def is_valid_heap(queue):
    """Check the max-heap rule and that the lookup dictionary matches the list."""
    for i, patient in enumerate(queue.heap):
        # The dictionary must point at the patient's real position.
        if queue.patient_lookup[patient.name] != i:
            return False
        # Every parent must be at least as severe as its child.
        if i > 0 and queue.heap[(i - 1) // 2].severity < patient.severity:
            return False
    return len(queue.patient_lookup) == len(queue.heap)


def run_large_demo(num_patients=100, num_updates=30, seed=42):
    """
    Add 100 patients, change the severity of 30 of them, then treat everyone.
    Checks that the heap stays valid and that patients come out most severe first.
    """
    rng = random.Random(seed)   # fixed seed: same example on every run
    er = EmergencyRoomPriorityQueue()
    names = [f"Patient {i:03d}" for i in range(num_patients)]

    # add_patient prints one line per call
    with contextlib.redirect_stdout(io.StringIO()):
        for name in names:
            er.add_patient(name, rng.randint(1, 100))
        # Re-adding an existing name updates that patient's severity.
        for _ in range(num_updates):
            er.add_patient(rng.choice(names), rng.randint(1, 100))

    # The order we expect patients to be treated in: highest severity first.
    expected = sorted((p.severity for p in er.heap), reverse=True)

    print(f"Large example: {len(er.heap)} patients queued after {num_updates} severity updates")
    print()
    print(" Heap valid:", is_valid_heap(er))
    print()
    treated = []
    with contextlib.redirect_stdout(io.StringIO()):
        while er.heap:
            treated.append(er.peek())
            er.treat_next_patient()

    print(" \n First 5 treated:", ", ".join(str(p) for p in treated[:5]))
    print("  \n Treated in most-severe-first order:",
          [p.severity for p in treated] == expected)
    print()




if __name__ == "__main__":
    er = EmergencyRoomPriorityQueue()

    er.add_patient("Alex", 10)
    er.add_patient("Jordan", 7)
    er.add_patient("Sam", 4)

    er.display_queue()

    # Duplicate name: updates Alex instead of adding a second Alex.
    er.add_patient("Alex", 15)

    er.display_queue()

    er.treat_next_patient()

    er.display_queue()

    # Large example: 100 patients plus 30 severity updates.
    run_large_demo()


