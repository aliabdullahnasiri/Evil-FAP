# sudo ifconfig ap0 up 192.168.1.1 netmask 255.255.255.0
# sudo route add -net 192.168.1.0 netmask 255.255.255.0 gw 192.168.1.1

sudo ip addr add 192.168.1.1/24 dev ap0
sudo ip link set ap0 up
