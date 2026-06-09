#!/bin/sh 
sum() {
      if test $# -eq 2
      then
	x=`expr $1 + $2`
	echo $x
      fi
}

sum $1 $2

if [ $# -eq 2 ]
then
   echo The sum of $1 and $2 is `sum $1 $2`
fi
