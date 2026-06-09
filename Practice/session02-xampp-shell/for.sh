#!/bin/bash
#for i in 3 2 5 7 
#do
#	   temp=$(( $i * 5 ))
#	   echo  "$i times 5 is $temp"
#done


#!/bin/bash
#n=10  # Giả sử n = 10

#for (( i=1; i<=n; i++ ))
#do
#    temp=$(( $i * 5 ))
#    echo "$i times 5 is $temp"
#done


#!/bin/bash
# Lưu ý: Cách này chỉ dùng được với số cố định, ví dụ {1..10}
for i in {1..`$0`}
do
    temp=$(( $i * 5 ))
    echo "$i times 5 is $temp"
done



