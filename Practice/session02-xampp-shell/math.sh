#!/bin/sh
	 	if [ $# -ne 2 ]
		then
			echo $0 can hai tham so
			exit
		else
			count=$1
			#count=`expr $count + $2`
			count=$((count+$2))
		 	echo $count
		fi

