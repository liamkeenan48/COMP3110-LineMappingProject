#include <stdio.h>

struct Person {
    char *name;
    int age;
};

int main() {
    struct Person p = {"Alice", 20};
    printf("Name: %s\n", p.name);
    printf("Age: %d\n", p.age);
    return 0;
}
