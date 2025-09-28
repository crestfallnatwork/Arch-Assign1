#include "../utils/utils.h"
#include <iostream>
int main(int argc, char **args) {
  double **A, **B, **C;
  int N = parse_cmd_line(argc, args);
  alloc_matrices(A, B, C, N);
  std::cout << "initialization done, square matrix size: " << N << std::endl;
  for (int k = 0; k < N; k++) {
    for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
        A[i][j] += B[i][k] * C[k][j];
      }
    }
  }
}
