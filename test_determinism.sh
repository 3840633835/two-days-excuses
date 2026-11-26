#!/bin/sh
# Determinism check: run main.py twice into two fresh dirs and require
# byte-identical output, identical to the committed entry.txt, inside
# the kit's 1-200 character gate.
set -eu
cd "$(dirname "$0")"

rm -rf /tmp/twodays-run1 /tmp/twodays-run2
MAKEFUN_OUTPUT_DIR=/tmp/twodays-run1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/twodays-run2 python3 main.py

cmp /tmp/twodays-run1/entry.txt /tmp/twodays-run2/entry.txt
cmp /tmp/twodays-run1/entry.txt entry.txt

python3 -c "
t = open('/tmp/twodays-run1/entry.txt', encoding='utf-8').read()
assert 1 <= len(t) <= 200, 'gate failed: %d chars' % len(t)
assert t.strip(), 'gate failed: only white space'
assert '\n' not in t and '\r' not in t, 'gate failed: not one line'
print('gate OK: %d chars, %d bytes, one line, no trailing newline' % (len(t), len(t.encode('utf-8'))))
"

echo "determinism OK: two runs byte-identical and matching entry.txt"
