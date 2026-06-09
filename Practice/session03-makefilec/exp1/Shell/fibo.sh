#!/bin/sh

# Kiểm tra tham số đầu vào
if [ $# -ne 1 ]; then
   echo "Cach dung: $0 <n>"
   exit
fi

n=$1
f0=0
f1=1

# Trường hợp đặc biệt nếu n = 0 hoặc n = 1
if [ $n -eq 0 ]; then
    echo "fibo cua 0 la 0"
    exit
elif [ $n -eq 1 ]; then
    echo "fibo cua 1 la 1"
    exit
fi

# Vòng lặp tính từ số thứ 2 đến n
sofi=2
while [ $sofi -le $n ]
do
  fibo=$((f1 + f0))
  f0=$f1
  f1=$fibo
  sofi=$((sofi + 1))
done

echo "fibo cua $n la $f1"
