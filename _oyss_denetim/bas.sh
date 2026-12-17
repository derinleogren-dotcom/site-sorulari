#!/bin/bash
f=$1; d=$(dirname $f); R=/home/user/qc/kod
case $f in
 ilkokul_havuz/*) kod=$(basename $(dirname $d)); out=$(ls $d/*_OYSS_cozumlu.pdf 2>/dev/null | head -1); out=${out:-$d/${kod}_OYSS_cozumlu.pdf}; s=$R/a_duzeni.py;;
 ortaokul_din/*) kod=$(basename $(dirname $d)); out=$(dirname $d)/${kod}_OYSS_Cevapli.pdf; s=$R/a_duzeni_puanlama.py;;
 ortaokul_sosyal/*) out=$(ls $d/*OYSS-cozumlu.pdf 2>/dev/null | head -1); out=${out:-$d/OYSS-cozumlu.pdf}; s=$R/a_duzeni_puanlama.py;;
 *) out=$d/OYSS-cozumlu.pdf; [ -f $d/$(basename $f .json)-cozumlu.pdf ] && out=$d/$(basename $f .json)-cozumlu.pdf; s=$R/a_duzeni_puanlama.py;;
esac
(cd $d && python3 $s $(basename $f) --cozumlu -o /home/user/site-sorulari/$out >/dev/null 2>&1) && echo "OK $out" || echo "HATA $f"
