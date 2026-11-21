#!/bin/sh
# Atalho: reconstroi o NES (ver tools/build_board.sh).
exec sh "$(dirname "$0")/build_board.sh" nes
