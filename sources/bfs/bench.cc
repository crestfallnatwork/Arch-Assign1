#include <chrono>
#include <iostream>

inline void visit(int &node) { node = 1; }
int main() {
  int iterations = 10000000;
  int size = 1024;
  int **node = new (int *);
  int *neighbours = new int[size];
  *node = neighbours;

  std::chrono::high_resolution_clock clk;

  std::chrono::nanoseconds tm;

  for (int i = 0; i < iterations; ++i) {
    auto start = clk.now();
    auto nieghbours = *node;
    for (int i = 0; i < size; ++i) {
      visit(neighbours[i]);
    }
    auto end = clk.now();
    tm += (end - start);
  }
  std::cout << tm.count() / iterations << std::endl;
}
