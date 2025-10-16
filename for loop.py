# include <stdio.h>
int
main()
{
    int
i;
for (i = 0;i < 5; i++)
{
    printf("i = %d\n", i);
}
return 0;

}

/ *
o / p
i = 0
i = 1
i = 2
i = 3
i = 4

    * /


#include<stdio.h>
int main() {
    int count = 1;
    while(count <=5 ) {
        printf("count is: %d\n", count);
        count++;
    }
    return 0;
}

/*
o/p
count is: 1
count is: 2
count is: 3
count is: 4
count is: 5

*/