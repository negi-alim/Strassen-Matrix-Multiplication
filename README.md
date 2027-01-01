# Strassen Matrix Multiplication

An implementation of **Strassen's Matrix Multiplication Algorithm** using Python and NumPy.

This project demonstrates an efficient approach to matrix multiplication by applying the divide-and-conquer strategy and reducing the number of recursive multiplications.

## Overview

Strassen's algorithm is an efficient matrix multiplication algorithm that improves upon the conventional matrix multiplication method.

Unlike the traditional approach, which requires eight multiplications when dividing two matrices into four submatrices, Strassen's algorithm uses only seven recursive multiplications.

This reduction improves the theoretical time complexity of the algorithm.

## Features

- Implementation of Strassen's recursive matrix multiplication algorithm.
- Divide-and-conquer approach.
- Automatic matrix padding to the nearest power of two.
- Support for square matrices with dimensions that are not necessarily powers of two, provided the input matrices have compatible dimensions.
- Matrix operations implemented using NumPy.
- Example implementation using two 4×4 matrices.

## Technologies Used

- **Python** – Main programming language.
- **NumPy** – Used for matrix representation and mathematical operations.

## Algorithm Explanation

Strassen's algorithm divides two square matrices into four smaller submatrices:

\[
A = \begin{bmatrix}
A_{11} & A_{12} \\
A_{21} & A_{22}
\end{bmatrix}
\]

\[
B = \begin{bmatrix}
B_{11} & B_{12} \\
B_{21} & B_{22}
\end{bmatrix}
\]

Instead of performing eight recursive multiplications, it calculates seven intermediate products:

\[
M_1=(A_{11}+A_{22})(B_{11}+B_{22})
\]

\[
M_2=(A_{21}+A_{22})B_{11}
\]

\[
M_3=A_{11}(B_{12}-B_{22})
\]

\[
M_4=A_{22}(B_{21}-B_{11})
\]

\[
M_5=(A_{11}+A_{12})B_{22}
\]

\[
M_6=(A_{21}-A_{11})(B_{11}+B_{12})
\]

\[
M_7=(A_{12}-A_{22})(B_{21}+B_{22})
\]

The resulting submatrices are calculated as follows:

\[
C_{11}=M_1+M_4-M_5+M_7
\]

\[
C_{12}=M_3+M_5
\]

\[
C_{21}=M_2+M_4
\]

\[
C_{22}=M_1-M_2+M_3+M_6
\]

Finally, the four resulting submatrices are combined to construct the final product matrix.

## Time Complexity

The recurrence relation for Strassen's algorithm is:

\[
T(n)=7T(n/2)+O(n^2)
\]

Using the Master Theorem, its time complexity is:

\[
T(n)=O(n^{\log_2 7})
\]

Approximately:

\[
T(n)=O(n^{2.807})
\]

This is theoretically faster than conventional matrix multiplication, which has a time complexity of \(O(n^3)\).

## Matrix Padding

Strassen's algorithm works most conveniently with square matrices whose dimensions are powers of two.

To handle other dimensions, this implementation uses a padding technique.

The `pad_matrix()` function:

1. Determines the smallest power of two greater than or equal to the matrix dimension.
2. Creates a new square matrix with that dimension.
3. Copies the original matrix into the upper-left section.
4. Fills the remaining elements with zeros.

After multiplication, the extra rows and columns are removed to restore the original result dimensions.

## Project Structure

```text
Strassen-Matrix-Multiplication/
│
├── Strassen.py
├── README.md
└── Report.pdf
```

`Report.pdf` represents the written Persian project report, which is provided separately.

## Requirements

- Python 3.x
- NumPy

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Strassen-Matrix-Multiplication.git
```

Navigate to the project directory:

```bash
cd Strassen-Matrix-Multiplication
```

Install the required dependency:

```bash
pip install numpy
```

## Usage

Run the Python file:

```bash
python Strassen.py
```

The program initializes two 4×4 matrices, multiplies them using Strassen's algorithm, and displays the resulting matrix.

## Example

**Input Matrix A:**

```text
1   2   3   4
5   6   7   8
9   10  11  12
13  14  15  16
```

**Input Matrix B:**

```text
16  15  14  13
12  11  10  9
8   7   6   5
4   3   2   1
```

**Expected Output:**

```text
Strassen Matrix Multiplication Result:
[[ 80.  70.  60.  50.]
 [240. 214. 188. 162.]
 [400. 358. 316. 274.]
 [560. 502. 444. 386.]]
```

## Project Report

A separate written report in **Persian (Farsi)** is also available for this project.

The report provides additional explanations of the algorithm, its implementation, mathematical operations, and the theoretical analysis of its time complexity.

## Notes and Limitations

- The current implementation is designed for square matrices.
- Both input matrices must have compatible dimensions and must be square.
- Matrix dimensions are automatically adjusted through zero-padding when necessary.
- The implementation uses recursive calls and NumPy operations.
- Although Strassen's algorithm has better asymptotic complexity than conventional matrix multiplication, it may not be faster for small matrices because of recursion and additional matrix operations.

## Author

**Negar Alimohammadian**

- GitHub: [@negi-alim](https://github.com/negi-alim)
- LinkedIn: [Negar Alimohammadian](https://linkedin.com/in/negar-alimohammadian-90a4b732b)

---

*This project was developed as an implementation and study of Strassen's Matrix Multiplication Algorithm.*
