#include <stdio.h>
#include<string.h>
int main(){
	char str[20];
	scanf("%s",str);
	int c1=0;
	int c2=0;	
	for(int i=0;i<strlen(str);i++){
		if(str[i]=='z'){
			c1+=1;
		}
		else{
			c2+=1;
		}
	}
	if(2*c1==c2){
		printf("yes");
	}
	       // Writing output to STDOUT
}
