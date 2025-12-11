#include <stdio.h>

int main() {
    int sum = 0;
    for (int i = 1; i <= 3; i++) {
        sum += i;
        printf("i = %d, sum = %d\n", i, sum);
    }
    printf("Final sum = %d\n", sum);
    return 0;
}
