#bin/bash
grep -v not <perf.train.out | sponge perf.train.out
cat perf.train.out | grep cycles | awk '{print $2}' | tr -d ',' >data/cycles
cat perf.train.out | grep inst_retired.any | awk '{print $2}' | tr -d ',' >data/ins
cat perf.train.out | grep mem_load_retired.l1_miss | awk '{print $2}' | tr -d ',' >data/l1_dcache_miss
cat perf.train.out | grep frontend_retired.l1i_miss | awk '{print $2}' | tr -d ',' >data/l1_icache_misses
cat perf.train.out | grep mem_load_retired.l2_miss | awk '{print $2}' | tr -d ',' >data/l2_miss
cat perf.train.out | grep mem_load_retired.l3_miss | awk '{print $2}' | tr -d ',' >data/dram_fills
cat perf.train.out | grep frontend_retired.itlb_miss | awk '{print $2}' | tr -d ',' >data/itlb_misses
cat perf.train.out | grep dtlb_load_misses.walk_completed | awk '{print $2}' | tr -d ',' >data/dtlb_misses
cat perf.train.out | grep br_misp_retired.cond | awk '{print $2}' | tr -d ',' >data/branch_misses
paste data/ins data/cycles | awk '{print $1/$2}' | nl -i 30 -v 30 >data/ipc
cd data
(
  echo "cycles,ins,l1_icache_misses,itlb_misses,branch_misses,l1_dcache_miss,l2_miss,dtlb_misses,dram_fills"
  paste -d ',' cycles ins l1_icache_misses itlb_misses branch_misses l1_dcache_miss l2_miss dtlb_misses dram_fills
) >data.csv
awk -F',' 'NR==1 {print $0",base"} NR>1 {print $0","($2 - ($3+$4+$5+$6+$7+$8+$9))}' data.csv | sponge data.csv

# awk -F',' '{for (i=1; i<=NF; i++) if (i != 2) printf "%s%s", $i, (i==NF || i==NF-1 && N==NF ? ORS : ",")}' data.csv | sponge data.csv
