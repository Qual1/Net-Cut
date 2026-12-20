# ✂️ Net Cut

A **Python 3** network traffic control utility that uses `NFQUEUE` to allow or drop queued packets—enabling internet disconnection testing for a target when paired with ARP spoofing.

## ✨ What It Does

* **NFQUEUE Packet Control:** Binds to Linux `NFQUEUE` to inspect and handle traffic routed via `iptables`.

* **Accept Mode (Default):** Forwards queued packets normally so connectivity remains active during testing.

* **Drop Mode (`--drop`):** Drops queued packets to sever network connectivity for the target host.

## 🛠️ Requirements

* **🐍 Python:** Python 3

* **🐧 Operating System:** Linux with `iptables` and `NFQUEUE` support

* **🔐 Permissions:** Root / `sudo` privileges

* **📦 Dependencies:** Install required packages from `requirements.txt`

```
pip install -r requirements.txt

```

## 🔧 Setup

Configure an `iptables` rule to route packets into `NFQUEUE` before starting the script:

```
# For a remote target (after ARP spoofing):
sudo iptables -I FORWARD -j NFQUEUE --queue-num 0

# For local machine testing:
sudo iptables -I OUTPUT -j NFQUEUE --queue-num 0

```

## 🚀 Usage

Run in accept mode (default) or drop mode to cut traffic:

```
# Accept mode (default)
sudo python3 net_cut.py

# Drop mode (cuts internet for target)
sudo python3 net_cut.py --drop

```

| Flag | Option | Description | 
| ----- | ----- | ----- | 
| 🛑 `--drop` | `--drop` | Drop queued packets to cut network connectivity for the target | 

## 🧹 Cleanup

Flush the `iptables` rules when you finish testing:

```
sudo iptables --flush

```

## 📝 Notes

* ⚠️ **Root Required:** Must be executed with `sudo` / root privileges to bind to `NFQUEUE` and update `iptables`.

* 🖥️ **Linux Only:** Relies on Linux `iptables` and `NFQUEUE`.

* 🔒 **Authorized Testing Only:** Use strictly in controlled lab environments or on networks where you have explicit permission.