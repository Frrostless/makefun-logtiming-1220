from glob import*
from re import*
open((f:=glob('/input/*')[0]).replace('in','out'),'w').write(str(sum(map(int,findall('took=(\d+)ms',open(f).read())))))
