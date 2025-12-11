#include <stdio.h>

struct Person {
    char *name;
};

int main() {
    struct Person p = {"Alice"};
    printf("Name: %s\n", p.name);
    return 0;
}
