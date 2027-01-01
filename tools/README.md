# Tools

Fast C tools for contributors. One command each. No dependencies.

## Build
```sh
gcc -O3 -o verify verify.c
gcc -O3 -o bidir-fast ../bidir-fast.c
```

## 1. Check a proof
```sh
./verify chain "(x+y)" "(y+x)" "((x+y)+z)" "(z+(x+y))" "(z+(y+x))"
```
Prints `OK chain 2 steps` when every step is one hypothesis rewrite.

## 2. Check a countermodel
```sh
./verify countermodel 2 0110 0010 "(x+y)" "(y+x)" "(x*y)" "(y*x)"
```
Arguments: size n, plus table, times table, hypothesis left, hypothesis
right, goal left, goal right. Tables are n*n digits, row-major.
Prints `OK countermodel n=2` when the hypothesis holds for all values
and the goal fails for one.

## 3. Search for proofs
```sh
./bidir-fast ../sample200.txt solved.txt
```
Prints the known test and how many relations were solved.
Solved relation ids and chain lengths go to `solved.txt`.

## Rule
A settlement counts only when `verify` accepts its certificate.
