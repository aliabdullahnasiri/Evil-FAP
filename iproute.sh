OUT=wlx90de80b33c8e
IN=ap0

sudo iptables --flush
sudo iptables --table nat --append POSTROUTING --out-interface $OUT -j MASQUERADE
sudo iptables --append FORWARD --in-interface $IN -j ACCEPT
sudo iptables -t nat -A POSTROUTING -j MASQUERADE

echo 1 | sudo tee /proc/sys/net/ipv4/ip_forward
