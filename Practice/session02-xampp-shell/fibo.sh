#!/bin/sh
if [ $# -ne 1 ]
then
   echo $0 can mot tham 
   exit
fi
f0=0
f1=1
sofi=1
while [ $sofi -le $1 ]
do
  fibo=$(( $f1 + $f0 ))   
  f0=$f1
  f1=$fibo
  sofi=`expr $sofi + 1`
  echo $fibo $f0 $f1 $sofi
done
echo fibo cua $1 la $fibo
