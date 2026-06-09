#! /bin/sh

dir=$1

for file in $( find $dir -type f -name '*')

do 
	echo $file
done

