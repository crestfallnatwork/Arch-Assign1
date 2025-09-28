#include "../utils/utils.h"
#include <iostream>
int main(int argc, char **args) {
  double **A, **B, **C;
  int N = parse_cmd_line(argc, args);
  alloc_matrices(A, B, C, N);
  std::cout << "initialization done, square matrix size: " << N << std::endl;
  int b = 32;
  for (int k = 0; k < N; k = k + b) {
    for (int i = 0; i < N; i = i + b) {
      for (int j = 0; j < N; j = j + b) {
        for (int kk = k; kk < k + b; kk++) {
          for (int ii = i; ii < i + b; ii++) {
            for (int jj = j; jj < j + b; jj++) {
              A[ii][jj] += B[ii][kk] * C[kk][jj];
            }
          }
        }
      }
    }
  }
}
