Compile:  
```
SERIAL=1 make all
```
Run:  
`./bfs -u 25 -n 10`  
PAPI:  
```
export PAPI_EVENTS="ANY_DATA_CACHE_FILLS_FROM_SYSTEM:DRAM_IO_NEAR,ANY_DATA_CACHE_FILLS_FROM_SYSTEM:DRAM_IO_FAR"
./bfs -u 25 -n 10
```
