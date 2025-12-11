#include <stdio.h>

int main() {
    int x = 5;
    int *p = &x;
    printf("Value: %d\n", *p);
    *p = 10;
    printf("New value: %d\n", x);
    return 0;
}
