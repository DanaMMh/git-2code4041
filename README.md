# Emergency Room Priority Queue

This project implements a Priority Queue using a Binary Max Heap for managing emergency room patients.

Patients are assigned a severity score. The patient with the highest severity is always treated first.

Unlike a standard priority queue, this implementation supports updating existing patients rather than creating duplicate records.

Example:

Alex (10)

Later:

Alex (15)

Instead of creating two Alex entries, the existing patient record is updated and the heap reorganizes itself.

## Data Structure

Binary Max Heap

## Features

- Insert patients
- Remove highest-priority patient
- View next patient
- Prevent duplicate patient entries
- Update patient severity
- Maintain heap order after updates

## Algorithm

The heap maintains the property that every parent node has a severity greater than or equal to its children.

Two operations maintain the heap:

### Bubble Up

Used after insertion.

### Bubble Down

Used after removal or priority reduction.

## Running

python emergency_room.py

## Sample Output

Added Alex with severity 10

Added Jordan with severity 7

Added Sam with severity 4

Updated Alex severity to 15

Treating: Alex (15)

## Complexity

Insert: O(log n)

Remove Highest Priority: O(log n)

Update Priority: O(log n)

Peek: O(1)