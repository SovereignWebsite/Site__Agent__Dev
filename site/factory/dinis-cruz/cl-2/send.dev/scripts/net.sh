#!/bin/bash
# net.sh <command...>: in a network of its own (unshare -n), with a card that leads nowhere. Needs iproute2.
# With loopback alone Chromium says that it is offline (navigator.onLine is false), and tests fail that are right.
ip link set lo up; ip link add d0 type veth peer name d1; ip addr add 10.99.0.2/24 dev d0
ip link set d0 up; ip link set d1 up; ip route add unreachable default; exec "$@"
