#!/bin/sh
if [ $# -ne 1 ]
then
   echo $0 can mot tham 
   exit
fi
gt=1
i=1

while [ $i -le $1 ]
do
  gt=$(( $gt * $i ))   
  i=`expr $i + 1`
done
echo giaithua cua $1 la $gt

