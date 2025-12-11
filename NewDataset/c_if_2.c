#include <stdio.h>

int main() {
    int age = 16;
    if (age >= 18) {
        printf("Adult\n");
    } else if (age >= 13) {
        printf("Teen\n");
    } else {
        printf("Child\n");
    }
    return 0;
}
