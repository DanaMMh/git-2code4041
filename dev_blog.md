Dev Blog: Emergency Room Priority Queue
Tools: Python, VS Code, git 
1: Choosing the project
Goal: A structure that always gives the most severe patient next and stays fast as the queue grows.
 
2: Heap implementation
What I built:
•	Patient (name, severity).
•	EmergencyRoomPriorityQueue with the heap stored in a list, using index math instead of pointers: parent = (i - 1) // 2, children = 2i + 1 and 2i + 2.
•	bubble_up for inserts: swap with the parent while more severe.
•	bubble_down for removals: swap with the more severe child until neither child is more severe.
•	treat_next_patient: remove the root, move the last patient into the root's spot (this keeps the tree complete), then bubble down.
* The heap is a complete binary tree, so its height is about log n. A patient moves at most one level per swap, and each swap is O(1).
 
3: Duplicate patients:
Problem: Adding the same name twice would create two entries, and finding the first one to update it would mean scanning the whole list, which is O(n).
Fix: Added patient_lookup, a dictionary from patient name to heap index.
•	Updating becomes a direct lookup.
•	swap updates the dictionary every time patients move, so it never points to a stale position. 
•	If the new severity is higher, the patient bubbles up. If it's lower, they bubble down.
 
4: Testing:
•	Ran the demo: add Alex 10, Jordan 7, Sam 4, update Alex to 15, treat the next patient. Alex was treated first, leaving Jordan and Sam.
* display_queue prints the heap in array order, which is not sorted. Only the first patient is guaranteed to be the most severe
 
5: Large example:
is_valid_heap() verifies the max-heap rule and that the lookup dictionary matches the list. Result: True.
•	Treating all 100 patients must come out most severe first. The treated order is compared against the severities sorted in descending order. Result: True.
 
6: Known limitations and next steps:
•	Patients with equal severity can be treated in either order. A fix is an arrival counter compared as (severity, -arrival).
•	Names are used as identities, so two different patients with the same name are treated as one. A patient ID would fix this.
•	Severity isn't validated.
•	There is no way to remove a patient who leaves without treatment.

