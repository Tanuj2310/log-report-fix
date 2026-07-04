#!/bin/bash
# pytest is baked into the environment image (environment/Dockerfile).
set -u

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

# test.sh itself should always exit 0 - the real result lives in reward.txt.
exit 0
