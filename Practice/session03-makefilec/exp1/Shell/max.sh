#!/bin/sh

if [ $# -ne 3 ]
then
   echo "Cach dung: $0 <so1> <so2> <so3>"
   exit
fi

if [ $1 -gt $2 -a $1 -gt $3 ]; then
    echo "$1 la so lon nhat"
elif [ $2 -gt $1 -a $2 -gt $3 ]; then
    echo "$2 la so lon nhat"
else 
    echo "$3 la so lon nhat"
fi

if [ $1 -lt $2 -a $1 -lt $3 ]; then
    echo "$1 la so nho nhat"
elif [ $2 -lt $1 -a $2 -lt $3 ]; then
    echo "$2 la so nho nhat"
else 
    echo "$3 la so nho nhat"
fi
