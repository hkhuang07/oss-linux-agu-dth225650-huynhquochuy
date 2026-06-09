#include"fun3.h"
#include <zlib.h>
fun3()
{
	printf ("hello world3 \n");
	gzFile * readfile;
	readfile = gzopen("temp.gz", "w");
	gzclose(readfile);
}
