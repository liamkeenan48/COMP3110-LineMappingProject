#include <stdio.h>

int main() {
    int nums[3] = {1, 2, 3};
    int sum = 0;
    for (int i = 0; i < 3; i++) {
        printf("%d\n", nums[i]);
        sum += nums[i];
    }
    printf("Sum = %d\n", sum);
    return 0;
}
