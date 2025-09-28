#include "../utils/utils.h"
#include <iostream>

int main(int argc, char **args) {
  int N = parse_cmd_line(argc, args);
  double **A, **B, **C;
  alloc_matrices(A, B, C, N);
  std::cout << "initialization done, square matrix size: " << N << std::endl;
  for (int i = 0; i < N; i++) {
    for (int j = 0; j < N; j++) {
      for (int k = 0; k < N; k++) {
        A[i][j] += B[i][k] * C[k][j];
      }
    }
  }
}
