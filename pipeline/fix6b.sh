#!/bin/bash
# fix6b.sh: re-render the hook of five scenario videos with an accurate tag, recombine, and copy all six into the repo clone
P=/mnt/project-files/cs-channel; G=/home/user/schoolcompscience; cd /tmp
for x in introcs_u2_data_and_binary:6 introcs_u3_algorithms:5 introcs_u5_networks:6 introcs_u6_security:6 apcsp_bi4:5; do
  g=${x%%:*}; k=${x##*:}
  python3 $P/pipeline/build_hook.py $g $k </dev/null | tail -1
  python3 $P/pipeline/combine.py $g </dev/null > /tmp/comb_$g.log 2>&1; head -1 /tmp/comb_$g.log
done
python3 $P/pipeline/final_meta.py </dev/null >/dev/null
for g in introcs_u2_data_and_binary introcs_u3_algorithms introcs_u4_part2 introcs_u5_networks introcs_u6_security apcsp_bi4; do
  r=$(grep "^$g " $P/pipeline/queue.txt | cut -d' ' -f2)
  cp $P/final/$g/video.mp4 $P/final/$g/captions.srt $P/final/$g/metadata.json $P/final/$g/description.txt $P/final/$g/thumbnail.png $G/$r/ && echo "copied $g -> $r"
done
