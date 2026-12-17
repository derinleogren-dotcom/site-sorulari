#!/bin/bash
while read f; do
 rel=${f#/home/user/oyss_fix/}; kod=$(basename $(dirname $(dirname $f)))
 out=/home/user/site-sorulari/$(dirname $rel); mkdir -p $out; cp $f $out/sorular.json
 python3 /mnt/project-files/sayfa_duzeni/kod/a_duzeni.py $f -o $out/${kod}_OYSS_ogrenci.pdf >/dev/null 2>&1 || echo "HATA $kod"
 python3 /mnt/project-files/sayfa_duzeni/kod/a_duzeni.py $f --cozumlu -o $out/${kod}_OYSS_cozumlu.pdf >/dev/null 2>&1 || echo "HATA $kod c"
done < /home/user/oyss_list.txt
echo BITTI
