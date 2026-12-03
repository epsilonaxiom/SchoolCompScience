#!/bin/bash
# fix6.sh: rebuild the six published videos chosen for re-upload (hook opening + slowed narration). No git here.
P=/mnt/project-files/cs-channel; cd /tmp
for x in introcs_u2_data_and_binary:6 introcs_u3_algorithms:5 introcs_u4_part2:6 introcs_u5_networks:6 introcs_u6_security:6 apcsp_bi4:5; do
  g=${x%%:*}; k=${x##*:}
  [ -f $P/final/$g/video.mp4 ] && continue
  python3 $P/pipeline/build_hook.py $g $k </dev/null | tail -1
  /tmp/venv/bin/python $P/pipeline/fix_audio.py $(python3 $P/pipeline/lessons_of.py $g) </dev/null | grep -c slowed
  python3 $P/pipeline/combine.py $g </dev/null | head -1
  python3 $P/pipeline/final_meta.py </dev/null >/dev/null
  echo "built $g $(date -u +%H:%M)"
done
