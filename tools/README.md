# Tools for contributors

Fast C tools, no dependencies. Build each with `gcc -O3 -o name name.c`.

## verify.c — independent certificate checker
Check a proof chain:
```sh
./verify chain "(x+y)" "(y+x)" "((x+y)+z)" "(z+(x+y))" "(z+(y+x))"
# OK chain 2 steps
```
Check a countermodel (n, plus table, times table, hypothesis, goal):
```sh
./verify countermodel 2 0110 0010 "(x+y)" "(y+x)" "(x*y)" "(y*x)"
# OK countermodel n=2
```
Tables are n*n digits, row-major. Exit code 0 means the certificate is valid.
