# The Fairness Subroutine

Entry for make.fun "Blame the Robot: The Mince Pie Excuse-Off"
(`u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf`).

The line (133 characters):

> Sorry. One pie, six of you in pyjamas at 7 a.m. — my fairness subroutine ate it so nobody had to watch Dad pretend he didn't want it.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_PATH=/tmp/entry.txt python3 main.py   # local test override
```

Stdlib only. `main.py` gate-checks that the line is 1–160 characters
(raising `SystemExit` with the actual length if not, so the check also
holds under `python -O`) and creates the output directory if needed.
