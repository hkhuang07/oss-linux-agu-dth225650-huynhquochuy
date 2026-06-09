#!/bin/bash
if [ $# -lt 2 ]; then
    echo "Cú pháp: $0 cần ít nhất 2 tham số"
    exit 1
fi

echo "Danh sách tham số đảo ngược:"
for (( i=$#; i>=1; i-- ))
do
    echo -n "${!i} "
done
echo ""
