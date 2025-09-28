#bin/bash
cat perf.train.out | grep cycles | awk '{print $2}' | tr -d ',' >data/cycles
cat perf.train.out | grep instructions | awk '{print $2}' | tr -d ',' >data/ins
cat perf.train.out | grep L1-dcache-load-misses | awk '{print $2}' | tr -d ',' >data/l1_dcache_miss
cat perf.train.out | grep L1-icache-load-misses | awk '{print $2}' | tr -d ',' >data/l1_icache_misses
cat perf.train.out | grep l2_cache_req_stat.ic_dc_miss_in_l2 | awk '{print $2}' | tr -d ',' >data/l2_miss
cat perf.train.out | grep ls_any_fills_from_sys.dram_io_all | awk '{print $2}' | tr -d ',' >data/dram_fills
cat perf.train.out | grep bp_l1_tlb_miss_l2_tlb_miss.all | awk '{print $2}' | tr -d ',' >data/itlb_misses
cat perf.train.out | grep ls_l1_d_tlb_miss.all_l2_miss | awk '{print $2}' | tr -d ',' >data/dtlb_misses
cat perf.train.out | grep branch-misses | awk '{print $2}' | tr -d ',' >data/branch_misses
cd data
(
  echo "cycles,ins,l1_icache_misses,itlb_misses,branch_misses,l1_dcache_miss,l2_miss,dtlb_misses,dram_fills"
  paste -d ',' cycles ins l1_icache_misses itlb_misses branch_misses l1_dcache_miss l2_miss dtlb_misses dram_fills
) >data.csv
awk -F',' 'NR==1 {print $0",base"} NR>1 {print $0","($2 - ($3+$4+$5+$6+$7+$8+$9))}' data.csv | sponge data.csv
awk -F',' '{for (i=1; i<=NF; i++) if (i != 2) printf "%s%s", $i, (i==NF || i==NF-1 && N==NF ? ORS : ",")}' data.csv | sponge data.csv
