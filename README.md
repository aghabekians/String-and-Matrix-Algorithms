# String Matching and Matrix Multiplication Algorithms

## Overview

This repository contains Python implementations of three
fundamental algorithms studied in the Theory of Algorithms
course.

The project focuses on understanding algorithmic principles,
implementing algorithms from scratch, and analyzing their
time and space complexity.

## Implemented Algorithms

| Algorithm | Category | Source Code |
|---|---|---|
| Knuth-Morris-Pratt (KMP) | String Matching | [KMP.py](./KMP.py) |
| Boyer-Moore | String Matching | [Boyer_Moore.py](./Boyer_Moore.py) |
| Matrix Multiplication | Numerical Algorithms | [Matrix_Multiplication.py](./Matrix_Multiplication.py) |

All algorithms are implemented using pure Python without
external libraries or built-in algorithm implementations.

---

# 1. Knuth-Morris-Pratt (KMP) Algorithm

## Theoretical Background

The Knuth-Morris-Pratt algorithm is an efficient
string-matching algorithm used to find all occurrences
of a pattern within a given text.

Unlike the naive string-matching algorithm, KMP avoids
unnecessary repeated comparisons by using information
obtained from previously matched characters.

The main idea is to preprocess the pattern and construct
an auxiliary array called **LPS**.

## Longest Proper Prefix which is also Suffix (LPS)

The LPS array stores the length of the longest proper
prefix of each pattern prefix that is also its suffix.

A proper prefix is a prefix that is shorter than the
complete string.

For example:

    Pattern: A B A B A C
    Index:   0 1 2 3 4 5
    LPS:     0 0 1 2 3 0

| Index | Substring | Matching Prefix and Suffix | LPS |
|---:|---|---|---:|
| 0 | A | None | 0 |
| 1 | AB | None | 0 |
| 2 | ABA | A | 1 |
| 3 | ABAB | AB | 2 |
| 4 | ABABA | ABA | 3 |
| 5 | ABABAC | None | 0 |

When a mismatch occurs, the LPS array determines how much
of the previously matched pattern can still be reused.

## Algorithm Steps

### Preprocessing Phase

1. Initialize the LPS array with zeros.
2. Compare the current character with the character
   at the current prefix position.
3. If the characters match, increase the prefix length.
4. Store the prefix length in the LPS array.
5. If a mismatch occurs, use previous LPS values.
6. Continue until the entire pattern is processed.

### Searching Phase

1. Initialize two indices for the text and pattern.
2. Compare the corresponding characters.
3. If they match, move both indices forward.
4. If the complete pattern matches, record its position.
5. If a mismatch occurs, update the pattern index
   using the LPS array.
6. Continue until the entire text is processed.

The text index never moves backward.

## Implementation Details

The implementation contains two main functions:

### `make_lps(pattern)`

Constructs the LPS array for the given pattern.

### `kmp(text, pattern)`

Searches the text using the LPS array and returns
the starting positions of all pattern occurrences.

Overlapping occurrences are also detected.

## Main Variables

| Variable | Description |
|---|---|
| `text` | Input text |
| `pattern` | Pattern to search for |
| `lps` | Longest prefix-suffix array |
| `length` | Current matching prefix length |
| `i` | Current text or preprocessing index |
| `j` | Current pattern index |
| `result` | Starting positions of matches |

## Worked Example

**Input:**

    text = "ababaabababa"
    pattern = "aba"

The LPS array for the pattern is:

    [0, 0, 1]

The pattern occurs at the following positions:

    [0, 2, 5, 7, 9]

**Program Output:**

    LPS: [0, 0, 1]
    Positions: [0, 2, 5, 7, 9]

All positions use zero-based indexing.

## Complexity Analysis

Let:

- **n** — length of the text.
- **m** — length of the pattern.

| Operation | Complexity |
|---|---|
| LPS Construction | O(m) |
| Searching | O(n) |
| Total Time Complexity | O(n + m) |
| Auxiliary Space Complexity | O(m) |

The auxiliary space complexity excludes the returned
list of matching positions.

## Advantages

- Linear time complexity.
- Avoids repeated character comparisons.
- Supports overlapping occurrences.
- Efficient for repetitive texts and patterns.
- Guarantees predictable worst-case performance.

## Limitations

- Requires pattern preprocessing.
- Uses additional memory for the LPS array.
- The implementation rebuilds the LPS array
  for every search.

## Applications

- Text searching
- Search engines
- DNA sequence analysis
- Plagiarism detection
- Document processing
- Pattern recognition

---

# 2. Boyer-Moore Algorithm

## Theoretical Background

Boyer-Moore is a string-matching algorithm designed
to reduce the number of character comparisons.

Unlike KMP and naive string matching, Boyer-Moore
compares characters from right to left within the
current pattern alignment.

When a mismatch occurs, the algorithm calculates
how far the pattern can safely move forward.

This implementation uses two fundamental rules:

- **Bad Character Rule**
- **Good Suffix Rule**

## Bad Character Rule

When a mismatch occurs, the algorithm examines
the mismatched character in the text.

If this character exists in the pattern, the pattern
can be shifted according to its last occurrence.

If the character does not exist in the pattern,
the algorithm can move past that character.

The shift is calculated as:

$$
shift_{bad} = j - last(c)
$$

Where:

- **j** — position of the mismatch in the pattern.
- **c** — mismatched text character.
- **last(c)** — last occurrence of c in the pattern.

If the character does not exist in the pattern,
its last occurrence is defined as -1.

### Example

    Text:     A B X A B C
    Pattern:  A B C
                  ↑
               Mismatch

The character X does not exist in the pattern.

The algorithm can shift the pattern three positions
forward without checking the intermediate alignments.

    Text:     A B X A B C
    Pattern:        A B C

A complete match is found.

## Good Suffix Rule

If several characters match before a mismatch occurs,
the matched suffix contains useful information.

Instead of discarding this information, the algorithm
uses it to determine a safe pattern shift.

The algorithm searches for another valid occurrence
of the matched suffix inside the pattern.

If no suitable occurrence exists, it attempts to
align a suffix of the matched part with a prefix
of the pattern.

This rule helps avoid unnecessary repeated comparisons,
especially when long suffixes have already matched.

## Combining Both Rules

The final shift is determined by taking the maximum
of the two calculated shifts and 1.

$$
shift = \max(1, shift_{bad}, shift_{good})
$$

This guarantees that the pattern always moves forward
without skipping valid matches.

## Algorithm Steps

### Preprocessing Phase

1. Create a dictionary of the last occurrence
   of each character in the pattern.
2. Construct the Good Suffix shift array.
3. Calculate valid shifts using pattern borders.

### Searching Phase

1. Align the pattern with the beginning of the text.
2. Start comparing characters from right to left.
3. Continue until a mismatch or complete match occurs.
4. If a complete match is found, record its position.
5. Otherwise, calculate the Bad Character shift.
6. Obtain the Good Suffix shift.
7. Move the pattern using the maximum valid shift.
8. Repeat until all possible alignments are processed.

## Implementation Details

### `make_good_suffix(pattern)`

Constructs the Good Suffix shift array using
information about pattern borders.

A border is a proper prefix of a string that
is also its suffix.

### `boyer_moore(text, pattern)`

Constructs the Bad Character dictionary, obtains
the Good Suffix array and searches the input text.

The function returns the starting positions of
all detected pattern occurrences.

## Main Variables

| Variable | Description |
|---|---|
| `text` | Input text |
| `pattern` | Pattern to search for |
| `n` | Text length |
| `m` | Pattern length |
| `last` | Last occurrence of each pattern character |
| `shift` | Good Suffix shift array |
| `border` | Pattern border positions |
| `good` | Precomputed Good Suffix shifts |
| `bad` | Calculated Bad Character shift |
| `pos` | Current pattern alignment |
| `j` | Current comparison index |
| `result` | Detected matching positions |

## Worked Example

**Input:**

    text = "ababaabababa"
    pattern = "aba"

### Bad Character Dictionary

| Character | Last Occurrence |
|---|---:|
| a | 2 |
| b | 1 |

The algorithm compares the pattern from right to left
and uses the precomputed shifts whenever necessary.

**Program Output:**

    Positions: [0, 2, 5, 7, 9]

## Complexity Analysis

| Operation | Complexity |
|---|---|
| Bad Character Preprocessing | O(m) |
| Good Suffix Preprocessing | O(m) |
| Best-Case Searching | O(n / m) |
| Worst-Case Searching | O(n × m) |
| Auxiliary Space Complexity | O(m) |

The worst-case complexity applies to this implementation,
which does not include additional optimizations such
as the Galil rule.

The best-case searching complexity excludes preprocessing.

## Advantages

- Can skip multiple text positions.
- Often performs fewer comparisons than naive matching.
- Efficient for long patterns.
- Combines two complementary shifting rules.
- Supports overlapping pattern occurrences.

## Limitations

- More complex preprocessing than KMP.
- Performance depends on the text and pattern structure.
- Requires additional memory for shift tables.
- This implementation has quadratic worst-case behavior
  when text and pattern lengths grow together.

## Applications

- Text editors
- Search engines
- File searching
- Large document analysis
- DNA sequence searching
- Information retrieval

---

# 3. Matrix Multiplication

## Theoretical Background

Matrix multiplication is a fundamental mathematical
operation widely used in computer science, numerical
analysis, machine learning and computer graphics.

The operation combines two matrices to produce
a new matrix.

Two matrices can be multiplied only when the number
of columns in the first matrix equals the number
of rows in the second matrix.

Given:

- Matrix A with dimensions n × m.
- Matrix B with dimensions m × p.

The resulting matrix C has dimensions n × p.

$$
A_{n \times m} B_{m \times p} = C_{n \times p}
$$

## Mathematical Formula

Each element of the resulting matrix is calculated
by multiplying the corresponding row of matrix A
with the corresponding column of matrix B.

$$
C_{ij} = \sum_{k=0}^{m-1} A_{ik} B_{kj}
$$

Where:

- **i** — row index of matrix A.
- **j** — column index of matrix B.
- **k** — index used for the multiplication and summation.
- **C(i,j)** — resulting matrix element.

## Algorithm Steps

1. Receive two input matrices.
2. Check whether both matrices are nonempty.
3. Determine the dimensions of both matrices.
4. Validate that the matrices are rectangular.
5. Check whether their dimensions are compatible.
6. Create a result matrix initialized with zeros.
7. Iterate through each row of matrix A.
8. Iterate through each column of matrix B.
9. Multiply the corresponding elements.
10. Sum the products.
11. Store the calculated value in matrix C.
12. Return the resulting matrix.

## Implementation Details

### `matrix_mul(A, B)`

The function receives two matrices represented
as two-dimensional Python lists.

The implementation uses three nested loops:

    for i in range(rows):
        for j in range(cols):
            for k in range(common):
                C[i][j] += A[i][k] * B[k][j]

The outer loop selects a row.

The middle loop selects a column.

The inner loop calculates the dot product of
the selected row and column.

## Main Variables

| Variable | Description |
|---|---|
| `A` | First input matrix |
| `B` | Second input matrix |
| `C` | Resulting matrix |
| `rows` | Number of rows in matrix A |
| `cols` | Number of columns in matrix B |
| `common` | Shared matrix dimension |
| `i` | Current row index |
| `j` | Current column index |
| `k` | Multiplication index |

## Input Validation

The implementation checks the following conditions:

- Both matrices must be nonempty.
- Every row of matrix A must have the same length.
- Every row of matrix B must have the same length.
- The number of columns in matrix A must equal
  the number of rows in matrix B.

If a condition is violated, the function raises
a `ValueError`.

## Worked Example

Given the following matrices:

$$
A =
\begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix}
$$

$$
B =
\begin{bmatrix}
7 & 8 \\
9 & 10 \\
11 & 12
\end{bmatrix}
$$

Matrix A has dimensions 2 × 3.

Matrix B has dimensions 3 × 2.

Therefore, the resulting matrix has dimensions 2 × 2.

### Calculating the First Element

$$
C_{00} = 1 \cdot 7 + 2 \cdot 9 + 3 \cdot 11 = 58
$$

### Calculating the Second Element

$$
C_{01} = 1 \cdot 8 + 2 \cdot 10 + 3 \cdot 12 = 64
$$

### Calculating the Third Element

$$
C_{10} = 4 \cdot 7 + 5 \cdot 9 + 6 \cdot 11 = 139
$$

### Calculating the Fourth Element

$$
C_{11} = 4 \cdot 8 + 5 \cdot 10 + 6 \cdot 12 = 154
$$

### Resulting Matrix

$$
C =
\begin{bmatrix}
58 & 64 \\
139 & 154
\end{bmatrix}
$$

**Program Output:**

    [58, 64]
    [139, 154]

## Complexity Analysis

For matrices with dimensions n × m and m × p:

| Complexity | Value |
|---|---|
| Multiplication Time Complexity | O(n × m × p) |
| Input Validation Time | O(n + m) |
| Result Matrix Space | O(n × p) |
| Auxiliary Space Excluding Output | O(1) |

For two square matrices of size n × n:

$$
T(n) = O(n^3)
$$

$$
S(n) = O(n^2)
$$

The space complexity includes the resulting matrix.

## Matrix Multiplication Methods

| Method | Time Complexity for Square Matrices |
|---|---|
| Classical Multiplication | O(n³) |
| Standard Divide and Conquer | O(n³) |
| Strassen's Algorithm | O(n^2.807) |

This project implements the classical matrix
multiplication algorithm using three nested loops.

## Advantages

- Simple and understandable implementation.
- Supports rectangular and square matrices.
- Does not require external mathematical libraries.
- Demonstrates the mathematical definition directly.
- Includes input validation.

## Limitations

- Cubic time complexity for square matrices.
- Less efficient for large-scale numerical calculations.
- Does not use parallel processing.
- Does not implement advanced optimization methods.

## Applications

- Linear algebra
- Artificial intelligence
- Neural networks
- Machine learning
- Computer graphics
- Image processing
- Scientific computing
- Graph theory
- Numerical simulations

---

# Algorithm Comparison

## String Matching Algorithms

| Property | Naive | KMP | Boyer-Moore |
|---|---|---|---|
| Preprocessing | None | LPS Array | Shift Tables |
| Comparison Direction | Left to Right | Left to Right | Right to Left |
| Worst-Case Time | O(nm) | O(n + m) | O(nm)* |
| Auxiliary Space | O(1) | O(m) | O(m) |
| Overlapping Matches | Supported | Supported | Supported |
| Main Strategy | Direct Comparison | Prefix-Suffix | Pattern Shifting |

*The Boyer-Moore worst-case complexity refers to
the implementation used in this project.

## Overall Complexity Analysis

| Algorithm | Time Complexity | Auxiliary Space |
|---|---|---|
| KMP | O(n + m) | O(m) |
| Boyer-Moore | O(nm), worst case | O(m) |
| Matrix Multiplication | O(nmp) | O(1), excluding output |

The string-matching complexities exclude memory
required to store the detected matching positions.

---

# Project Structure

    String-and-Matrix-Algorithms/
    |
    |-- Knuth–Morris–Pratt.py
    |-- Boyer-Moore.py
    |-- Matrix_Multiplication.py
    |-- README.md

---

# Technologies and Concepts

- Python 3
- Lists
- Dictionaries
- Two-dimensional matrices
- String processing
- Prefix and suffix analysis
- Pattern preprocessing
- Nested loops
- Algorithm optimization
- Complexity analysis

No external libraries are required.

---

# How to Run

Make sure Python 3 is installed on your computer.

## Run KMP

    python Knuth–Morris–Pratt.py

## Run Boyer-Moore

    python Boyer-Moore.py

## Run Matrix Multiplication

    python Matrix_Multiplication.py

Each Python file contains an independent implementation
and a practical example that demonstrates its execution.

---

# Learning Objectives

The main objectives of this project are:

- Understand fundamental algorithm design principles.
- Implement algorithms from scratch using Python.
- Analyze time and space complexity.
- Understand the importance of preprocessing.
- Compare different string-matching strategies.
- Apply mathematical formulas through programming.
- Develop algorithmic and logical thinking.
- Understand the advantages and limitations of
  different algorithmic approaches.

---

# References

- Thomas H. Cormen, Charles E. Leiserson,
  Ronald L. Rivest, Clifford Stein.
  Introduction to Algorithms (CLRS).

- Donald E. Knuth, James H. Morris,
  Vaughan R. Pratt.
  Fast Pattern Matching in Strings, 1977.

- Robert S. Boyer, J. Strother Moore.
  A Fast String Searching Algorithm, 1977.

- Theory of Algorithms — University Lecture Materials.

---

# Conclusion

This project demonstrates three important algorithmic
approaches to string processing and mathematical
computation.

KMP demonstrates how preprocessing and prefix-suffix
relationships can improve string searching.

Boyer-Moore demonstrates how intelligent pattern shifts
can reduce unnecessary character comparisons.

Matrix multiplication demonstrates how mathematical
operations can be translated into structured algorithms
using nested loops.

Together, these implementations provide a practical
foundation for studying more advanced algorithms,
data structures and computational methods.
