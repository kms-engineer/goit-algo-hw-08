# Algorithms Homework 08

## Problem

Connect multiple cables of different lengths with minimum total cost. The cost of connecting two cables equals the sum of their lengths.

## Solution

Uses a **greedy algorithm** with **min-heap**:
1. Always connect the two shortest cables first
2. Add the merged cable back to the heap
3. Repeat until one cable remains

## Complexity

- **Time:** O(n log n)
- **Space:** O(n)

## Run

```bash
python task.py
```