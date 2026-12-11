#!/bin/bash
# usage: getsfx.sh <name> key=url key=url ...
n=$1; shift; mkdir -p sfx3/$n
for kv in "$@"; do k=${kv%%=*}; u=${kv#*=}; curl -s -o sfx3/$n/$k.mp3 -w "$n/$k %{http_code} %{size_download}\n" "$u"; done
