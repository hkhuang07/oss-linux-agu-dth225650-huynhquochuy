#include"fun3.h"
#include <zlib.h>
void fun3()
{
	gzFile  readfile;
	
	readfile = gzopen("temp.gz", "w");
	gzprintf(readfile, "Day la du lieu nén tu fun3");
	gzclose(readfile);
	
	printf ("hello world3 \n");
}
