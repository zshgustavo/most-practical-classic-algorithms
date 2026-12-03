# most-practical-classic-algorithms

Classic sorting algorithms implemented in C, Java, JavaScript, and Python, plus a placeholder package for search algorithms.

Each implementation is a standalone example: it copies the input (in the Python versions), sorts in ascending or descending order, and includes a `main` (or equivalent) demonstration.

## How to run

### Python

From the repository root:

```bash
python sorting/python/bubble_sort.py
python sorting/python/insertion_sort.py
python sorting/python/selection_sort.py
python sorting/python/merge_sort.py
python sorting/python/quicksort.py
python sorting/python/heap_sort.py
python sorting/python/radix_sort.py
```

Run the unit tests for the Python implementations with:

```bash
python -m unittest tests/test_python_sorting.py
```

`radix_sort` is intended for non-empty lists of non-negative integers.

### Java

Compile and run a class from `sorting/java`, for example:

```bash
javac sorting/java/BubbleSort.java
java -cp sorting/java BubbleSort
```

### C

```bash
gcc -o bubble_sort sorting/c/bubble_sort.c
./bubble_sort
```

### JavaScript

```bash
node sorting/javascript/bubbleSort.js
```

The same pattern applies to the other files in each language folder.

## Repository layout

| Path | Contents |
| --- | --- |
| `sorting/python/` | Bubble, insertion, selection, merge, quick, heap, and radix sort in Python. |
| `sorting/java/` | The same seven algorithms in Java. |
| `sorting/c/` | The same seven algorithms in C. |
| `sorting/javascript/` | The same seven algorithms in JavaScript. |
| `search/python/` | Placeholder package (`__init__.py` only) reserved for search algorithms. |
| `tests/test_python_sorting.py` | Unit tests for the Python sorting functions. |
