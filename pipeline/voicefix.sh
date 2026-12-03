#!/bin/bash
# rebuild_hooks.sh: recombine each unposted group with its hook intro, refresh metadata, push to the repo. Resumable.
P=/mnt/project-files/cs-channel; G=/home/user/schoolcompscience; D=$P/pipeline/voicefix_done.txt; touch $D; cd /tmp
sed -n '17,40p' $P/pipeline/queue.txt | while read g r; do
  grep -qx "$g" $D && continue
  /tmp/venv/bin/python $P/pipeline/fix_audio.py $(python3 $P/pipeline/lessons_of.py $g) </dev/null | grep -c slowed
  python3 $P/pipeline/combine.py $g </dev/null | head -1 || { echo "FAIL combine $g"; continue; }
  python3 $P/pipeline/final_meta.py </dev/null >/dev/null || { echo "FAIL meta $g"; continue; }
  cp $P/final/$g/video.mp4 $P/final/$g/captions.srt $P/final/$g/metadata.json $P/final/$g/description.txt $P/final/$g/thumbnail.png $G/$r/ || { echo "FAIL copy $g"; continue; }
  (cd $G && git add -A && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -q -m "Slow down rushed narration in $r

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TgNzgdMDDn4dCTXptsbsoV" && for i in 1 2 3 4; do git push -q </dev/null 2>&1 | tail -1 && break; sleep $((i*5)); done)
  [ "$(cd $G && git rev-parse HEAD)" = "$(cd $G && git ls-remote origin main </dev/null | cut -f1)" ] && { echo $g >> $D; rm -f $P/final/$g/video.mp4; echo "done $g $(date -u +%H:%M)"; } || echo "FAIL push $g"
done
python3 $P/pipeline/make_shorts.py $(sed -n '17,40p' $P/pipeline/queue.txt | cut -d' ' -f1) </dev/null | wc -l
cd $G && cp $P/shorts/*.mp4 $P/shorts/*.txt shorts/ && cp $P/pipeline/*.py $P/pipeline/*.sh pipeline/ && git add -A && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -q -m "Re-cut Shorts after the narration fix

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TgNzgdMDDn4dCTXptsbsoV" && git push -q </dev/null 2>&1 | tail -1; echo "ALLDONE $(git rev-parse --short HEAD) $(git ls-remote origin main </dev/null | cut -c1-7)"
