#!/usr/bin/env python3

import argparse
import netfilterqueue


def get_arguments():
    parser = argparse.ArgumentParser(description="Cut network access by dropping or accepting packets via NFQUEUE")
    parser.add_argument(
        "--drop",
        action="store_true",
        dest="drop",
        help="Drop all packets (cut internet). Default is to accept."
    )
    return parser.parse_args()


def process_packet(packet):
    if DROP_PACKETS:
        packet.drop()
    else:
        packet.accept()


if __name__ == "__main__":
    options = get_arguments()
    DROP_PACKETS = options.drop

    mode = "DROP (cutting internet)" if DROP_PACKETS else "ACCEPT"
    print(f"[+] Packet mode: {mode}")
    print("[*] Run: iptables -I FORWARD -j NFQUEUE --queue-num 0  (for remote target)")
    print("[*] Run: iptables -I OUTPUT -j NFQUEUE --queue-num 0   (for local machine)\n")

    queue = netfilterqueue.NetfilterQueue()
    queue.bind(0, process_packet)
    queue.run()
