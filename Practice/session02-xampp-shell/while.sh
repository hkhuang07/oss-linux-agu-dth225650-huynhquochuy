   #!/bin/bash
   i=10 
   while [ $i -gt 0 ]     # can also be  while  [ $i > 0 ] 
   do		
        echo $i
        i=`expr $i - 1`
   done
