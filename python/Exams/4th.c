#include<stdio.h>
#include<stdlib.h>
int main()
{
    int num[6];
    for(int i=0;i<5;i++){
        scanf("%d",&num[i]);
    }
    for(int i=0;i<5;i++){
        printf("%d",num[i]);
    }

    return 0;
}