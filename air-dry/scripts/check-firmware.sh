#!/bin/sh
set -eu
cc -std=c11 -Wall -Wextra -Werror -pedantic -Ifirmware/common firmware/common/protocol.c firmware/common/test_protocol.c -o /tmp/air-dry-protocol-test
/tmp/air-dry-protocol-test
for node in rack climate; do cc -std=c11 -Wall -Wextra -Werror -pedantic -Ifirmware/common -c "firmware/$node/main.c" -o "/tmp/air-dry-$node.o"; done
