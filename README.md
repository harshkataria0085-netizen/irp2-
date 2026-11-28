# IRP-II Assignment 5: Git/GitHub and DSA in Python

**Name:** Harsh Kataria  
**URN / Roll No.:** 2481090  
**GitHub username:** `harshkataria0085-netizen`  
**Repository:** `irp2-`

## Project structure

```text
irp2-/
├── README.md
├── .gitignore
├── problems/
│   ├── p1_reverse_words.py
│   ├── p2_binary_search.py
│   ├── p3_digit_sum.py
│   └── p4_pair_count.py
└── tests/
    ├── p1_input.txt
    ├── p1_expected.txt
    ├── p2_input.txt
    ├── p2_expected.txt
    ├── p3_input.txt
    ├── p3_expected.txt
    ├── p4_input.txt
    └── p4_expected.txt
```

## Requirements

- Python 3
- Git

## How to run

Run each program from the repository root:

```bash
python problems/p1_reverse_words.py
python problems/p2_binary_search.py
python problems/p3_digit_sum.py
python problems/p4_pair_count.py
```

Each program reads input from standard input.

## Problems

1. **Reverse word order:** Read a line of text and print its words in reverse order.
2. **Binary search:** Read `n`, then `n` sorted integers, then a target. Print its zero-based index, or `-1` if absent. The implementation does not use built-in search.
3. **Digit sum:** Read an integer and calculate the sum of its digits using recursion only.
4. **Pair count:** Read `n` and `k`, then `n` integers. Count index pairs `(i, j)` where `i < j` and `a[i] + a[j] == k`.

**Note:** The supplied assignment screenshot cuts off after “count pairs i…”. Problem 4 above uses the common interpretation “count pairs `i < j` whose sum is `k`”. Confirm this condition against the complete classroom prompt before submission.

## Test cases

The `tests/` directory contains one input file and one expected-output file for each problem. Example:

```bash
python problems/p1_reverse_words.py < tests/p1_input.txt
```

Compare the result with `tests/p1_expected.txt`.

## Git workflow requirement

The assignment requires at least 8 meaningful commits spread across 3 or more different calendar days, development on a branch named `dev`, and merging `dev` into `main`. Do the work over the required days; do not backdate or fabricate commits.

Suggested sequence:
- Day 1: initialize repository; add README and `.gitignore`; add and test problem 1.
- Day 2: add and test problems 2 and 3; improve documentation.
- Day 3: add and test problem 4; review tests; merge `dev` into `main`.

Use separate commits for meaningful changes. Example commands:

```bash
git init
git branch -M main
git add README.md .gitignore
git commit -m "Add project documentation and ignore rules"
git switch -c dev
# Add and commit each program and its tests in separate meaningful commits.
# After completing the work on the required days:
git switch main
git merge dev
git push -u origin main
```
## Author
Harsh Kataria
URN: 2481090

## Learning Outcomes
- Understand Git and GitHub.
- Implement searching algorithms.
- Practice recursion.
- Solve array-based problems.
  ## Time and Space Complexity

| Problem | Time Complexity | Space Complexity |
|---|---|---|
| Reverse Words | O(n) | O(n) |
| Binary Search | O(log n) | O(1) |
| Digit Sum | O(log n) | O(log n) |
| Pair Count | O(n) | O(n) |
## Testing
All four Python programs have sample input and expected output files in the tests folder.

The programs can be tested using standard input redirection.
## Project Structure

- problems/: Contains four Python programs.
- tests/: Contains input and expected output files.
- README.md: Project documentation.
- .gitignore: Files ignored by Git.
## Input and Output
Each problem has a separate input file and expected output file.
This helps verify the correctness of the solutions.
## Algorithms Used
- String manipulation
- Binary search
- Recursion
- Hash map for pair counting
## Conclusion
This assignment helped develop practical knowledge of Python programming, DSA concepts, and Git/GitHub version control.
