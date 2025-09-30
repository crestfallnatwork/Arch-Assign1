Compile:  
```
g++ 1.c -o 1.o -O2 -fno-tree-vectorize
g++ 2.c -o 2.o -O2 -fno-tree-vectorize
g++ 3.c -o 3.o -O2 -fno-tree-vectorize
g++ 4.c -o 4.o -O2 -fno-tree-vectorize
```
Run:  
`./1.o`  
Perf:  
```
perf stat -e $(awk '{sub(/ #.*/,""); print}' ./perf.conf | sed ':a;N;$!ba;s/\n/,/g') -I 500 -C 4 taskset -c 4 ./1.o 
```
Notes:  
Operational intensity is calculated by dividing the average `fp_ops_retired_by_type.all` by average `ls_any_fills_from_sys.dram_io_all`. The first few entries must be ignored because of initialization. A good rule of thumb is to remove all entries before initialization and remove a few entries after the initialization is done.  
