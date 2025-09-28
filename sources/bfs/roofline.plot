# Set graph title and labels
set title "BFS Roofline"
set xlabel "Operational Intensity (Traversals/byte)"
set ylabel "Throughput (Mega Traversals/s)"
set grid

set xrange [0:16]
set yrange [0:10000]

set logscale x 2
set logscale y 2

# Define the constants
peak_performance = 5000 
peak_bandwidth = 96000

DRAM(x) = peak_performance > (x*peak_bandwidth) ? (x*peak_bandwidth) : peak_performance

# Define the plot
plot DRAM(x), "bfs_data" using 1:2 title "Unoptimized" with points pt 7 ps 1.5 lc rgb "black", \
              "bfs_optimized_data" using 1:2 title "SIMD" with points pt 7 ps 1.5 lc rgb "red"
