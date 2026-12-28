#!/bin/bash
# batch.sh <outdir> <scale> <spp> <procs> : renders every scene, frames interleaved over N processes
cd "$(dirname "$0")/.."; . venv/bin/activate
out=$1; sc=$2; spp=$3; n=$4; shift 4; scenes=${@:-s0 s1 s2 s3 s4 s5}
mkdir -p $out/log
for ((i=0;i<n;i++)); do
 ( for s in $scenes; do
     N=$(python - <<P
import re;print(int(re.search(r'^N = (\d+)',open('src/$s.py').read(),re.M).group(1))-1)
P
)
     python src/go.py $s 0-$N/$n:$i $sc $spp $out 1 > $out/log/${s}_$i.log 2>&1 || echo "FAILED $s part $i" >> $out/log/errors.txt
   done ) &
done; wait; echo done > $out/log/finished
