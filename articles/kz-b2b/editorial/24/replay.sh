#!/bin/sh
set -eu
cd "$(dirname "$0")"
model=/usr/share/pocketsphinx/model/en-us
ffmpeg -nostdin -loglevel error -y -f lavfi -i "flite=textfile=reference.txt:voice=slt" -af 'aresample=16000,apad=pad_dur=2' -ac 1 note.wav
ffmpeg -nostdin -loglevel error -i note.wav -af "asr=rate=16000:hmm=$model/en-us:dict=$model/cmudict-en-us.dict:lm=$model/en-us.lm.bin,ametadata=mode=print:file=recognition.txt" -f null -
cat recognition.txt
