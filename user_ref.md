User Reference: Emergency Room Priority Queue

This guide explains how to run the program and how to manage patients in the queue.

Requirements to run the program:
Python

Concepts
Severity is a number. A higher number means more urgent, so a patient with severity 15 is treated before a patient with severity 7.
The queue always treats the most severe patient next, regardless of who arrived first.
A patient is identified by name. Names are case-sensitive, so "Alex" and "alex" are different patients.

*Adding a name that is already in the queue updates that patient. It does not add a second copy.
*If two patients have the same severity, either may be treated first.
*Calling treat_next_patient() on an empty queue prints No patients waiting. and does nothing else.
*The program does not check that severity is a sensible number. Use positive numbers.

Understanding the Output

display_queue does not show patients in priority order. The queue is stored as a heap, which only guarantees that the first patient listed is the most severe. The others may appear in any order. To find out who is treated next, use peek() or treat_next_patient(), not the order of the list.

Treating patients always goes from most to least severe. If you call treat_next_patient() repeatedly, the severities come out in descending order.

Troubleshooting:
1. A patient seems to be listed out of order=> display_queue prints heap order, not sorted order=> Use peek() to see who is next
2. A patient's severity changed unexpectedly=> The same name was added twice, which updates the patient=> Use unique names
3. Two patients were treated in an unexpected order=> They had equal severity=> Give them different severities
