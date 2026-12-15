#!/bin/sh
# Harden the digital macro with LibreLane in Docker (needs `colima start` first). Run in the background or from a terminal.
cd "$(dirname "$0")/.." && export PATH=/opt/homebrew/bin:$PATH
python3 -c 'import pty, os, sys; sys.exit(os.waitstatus_to_exitcode(pty.spawn(sys.argv[1:])))' .venv-ll/bin/librelane --dockerized digital/config.yaml > digital/run.log 2>&1 < /dev/null
echo EXIT $? >> digital/run.log
R=$(ls -d digital/runs/* | tail -1); tail -1 digital/run.log; echo $R
cat $R/error.log 2>/dev/null | cut -c1-200; grep -v STA-1140 $R/warning.log | cut -c1-200
grep -hE "Utilization|Core area" $R/*globalplacement/*.log | head -3; ls $R/final 2>/dev/null
