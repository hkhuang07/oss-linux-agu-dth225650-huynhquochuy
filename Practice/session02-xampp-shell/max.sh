#!/bin/sh
if [ $# -ne 3 ]
then
   echo $0 need 3 parameter
   exit
fi

if [ $1 -gt $2 -a  $1 -gt $3 ]; then
    echo "$1 la so lon nhat"
elif  [ $2 -gt $1 -a  $2 -gt $3 ]; then
    echo "$2 la so lon nhat"
else 
    echo "$3 la so lon nhat"
fi
