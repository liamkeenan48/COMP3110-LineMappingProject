#include <stdio.h>

int square(int x) {
    int result = x * x;
    return result;
}

int main() {
    printf("2^2 = %d\n", square(2));
    printf("3^2 = %d\n", square(3));
    return 0;
}
