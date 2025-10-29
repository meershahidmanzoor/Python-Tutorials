#include<stdio.h>
#include<string.h>
int count(char s[],char c){
    int x=0;
for(int i=0;i<strlen(s);i++){
    if(s[i]==c){
        x+=1;
    }
}
return x;
}
int main(){
    char string[100];
    scanf("%s",string);
    int coun=0;
    char max_freq;
    for(int i=0;i<strlen(string);i++){
        if(count(string,string[i])>coun){
         max_freq=string[i];
         coun=count(string,string[i]);

        }
    }
    printf("%c\n",max_freq);
    printf("%d",coun);
}