# dsa-two-pointer

Two pointer technique â€” use two indices moving toward each other to reduce O(nÂ²) to O(n).

## Problems covered

- Two sum on sorted array
- Remove duplicates in-place
- Palindrome check
- Container with most water
- Three sum

## The idea

Instead of nested loops checking every pair, use two pointers at opposite ends.
Move them based on comparison â€” shrinks the search space in a single pass.

```
array: [2, 7, 11, 15], target: 9
        L           R
2 + 15 = 17 > 9, move R left
2 + 11 = 13 > 9, move R left
2 + 7  = 9  âœ“ found at (0, 1)
```

## How to run

```bash
pytest tests/
```
