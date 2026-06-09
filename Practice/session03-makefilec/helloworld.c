#include <stdio.h>
#include <stdlib.h>
void main(int argc, char *argv[])
{
	if(argc != 3){
		printf("You must enter 2 parameter");
	}
	else
	{	
		printf("Fist parameter: %s\n",argv[1]);
		printf("Second parameter: %s\n",argv[2]);
		int sumab = atoi(argv[1]) + atoi(argv[2]);
		printf("Sum a + b = %d\n", sumab);
	}
}
