Compile:  
`make euler3d_cpu`  
Run:  
`./run`  
Perf:  
```
perf stat -e $(awk '{sub(/ #.*/,""); print}' ./perf.conf | sed ':a;N;$!ba;s/\n/,/g') -I 30 -C 4 taskset -c 4 ./run 2> perf.train.out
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
