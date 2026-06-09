#!/bin/sh
if [ $# -ne 3 ]
then
   echo $0 need 3 parameter
   exit
fi

if [ $1 -lt $2 -a  $1 -lt $3 ]; then
    echo "$1 la so be nhat"
elif  [ $2 -lt $1 -a  $2 -lt $3 ]; then
    echo "$2 la so be nhat"
else 
    echo "$3 la so be nhat"
fi
