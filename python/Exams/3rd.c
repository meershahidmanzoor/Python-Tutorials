//max borders in 2d character array
#include <stdio.h>
#include <stdlib.h>
int main()
{
    char ch, c;
    int arr[100][100];
    for (int i = 0; i < 3; i++)
    {
        for (int j = 0; j < 4; j++)
        {
            scanf("%c", &ch);
            arr[i][j] = ch;
        }
        scanf("%c", &c);
    }
    for (int i = 0; i < 3; i++)
    {
        for (int j = 0; j < 4; j++)
        {
            printf("%d\t", arr[i][j]);
        }
        printf("\n");
    }
    int count = 0;
    int max = 0;
    for (int i = 0; i < 3; i++)
    {
        for (int j = 0; j < 4; j++)
        {
            if (arr[i][j] == 35)
            {
                count++;
            }
            else
            {
                count = 0;
            }
        }
        if (max < count)
        {
            max = count;
        }
    }
    int arr1[100][100];
    for (int i = 0; i < 3; i++)
    {
        for (int j = 0; j < 4; j++)
        {
            arr1[j][i] = arr[i][j];
        }
    }
    for (int i = 0; i < 4; i++)
    {
        for (int j = 0; j < 3; j++)
        {
            printf("%d\t", arr1[i][j]);
        }
        printf("\n");
    }
int max1=0;
int count1=0;
    for (int i = 0; i < 4; i++)
    {
        for (int j = 0; j < 3; j++)
        {
            if (arr1[i][j] == 35)
            {
                count1++;
            }
            else
            {
                count1 = 0;
            }
        }
        if (max1 < count1)
        {
            max1 = count1;
        }
    }
    if(max>max1)
    printf("%d", max);
    else
    printf("%d",max1);
/*
35      46      35      46
35      35      46      35
35      46      46      46

35      35      35
46      35      46
35      46      46
46      35      46
*/
    return 0;
}