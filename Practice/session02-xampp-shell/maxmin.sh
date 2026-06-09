#!/bin/bash
if [ $# -lt 2 ]; then
    echo "Cú pháp: $0 cần ít nhất 2 tham số"
    exit 1
fi

max=$1
min=$1

for i in "$@"
do
    if [ "$i" -gt "$max" ]; then
        max=$i
    fi

    if [ "$i" -lt "$min" ]; then
        min=$i
    fi
done


echo "Số lớn nhất là: $max"
echo "Số nhỏ nhất là: $min"
