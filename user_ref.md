Purpose
The Emergency Room Priority Queue manages patients based on medical severity.
Patients with higher severity are always treated before patients with lower severity.
Concepts:
Severity is a number. A higher number means more urgent, so a patient with severity 15 is treated before a patient with severity 7.
The queue always treats the most severe patient next, regardless of who arrived first.
A patient is identified by name. Names are case-sensitive, so "Alex" and "alex" are different patients.
Notes:
Adding a name that is already in the queue updates that patient. It does not add a second copy.
If two patients have the same severity, either may be treated first.
Calling treat_next_patient() on an empty queue prints No patients waiting. and does nothing else.
The program does not check that severity is a sensible number. Use positive numbers.
