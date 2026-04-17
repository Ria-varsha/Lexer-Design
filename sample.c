#include <stdio.h>

int main() {
    int i = 0;
    int sum = 0;

    for (i = 1; i <= 5; i++) {
        sum = sum + i;
    }

    if (sum > 10) {
        sum = sum * 2;
    }

    return sum;
}