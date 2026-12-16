# Net Cut

A Python 3 tool to cut or allow network traffic using NFQUEUE. When used with ARP spoofing, it can drop all packets for a target on the network.

## Requirements

```
pip install -r requirements.txt
```

## Usage

Set up the iptables rule first:

```bash
# For a remote target (after ARP spoofing):
sudo iptables -I FORWARD -j NFQUEUE --queue-num 0

# For local machine:
sudo iptables -I OUTPUT -j NFQUEUE --queue-num 0
```

Run in accept mode (default):

```bash
sudo python3 net_cut.py
```

Run in drop mode (cuts internet for target):

```bash
sudo python3 net_cut.py --drop
```

## Cleanup

```bash
sudo iptables --flush
```

## Notes

- Must be run as root (`sudo`)
- Linux only
