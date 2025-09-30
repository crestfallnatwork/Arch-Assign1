Compile:  
`SERIAL=1 make all`  
Run:  
`./sssp -u 23 -n 6`  
Perf:  
```
perf stat -e $(awk '{sub(/ #.*/,""); print}' ./perf.conf | sed ':a;N;$!ba;s/\n/,/g') -I 30 -C 4 taskset -c 4 ./sssp -u 23 -n 6 2> perf.train.out
```
Extract Data:  
```
mkdir data 
bash extract_data.sh
```
IPC:  
Plot using `ipc` file in `data`.  
Model:  
`python model.py`
Notes:  
Different phases of the program were extracted by hand from `data.csv` using ipc data. Data for that is available in `traces`.
