#!/bin/bash
# usage: run.sh <id> <question>
cd "$(dirname "$0")/proj"
claude -p "$2" --output-format stream-json --verbose --permission-mode bypassPermissions > "../q$1.jsonl" 2> "../q$1.err"
echo "q$1 exit $?"
