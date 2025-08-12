# MAC Changer

This repository contains a simple Python script to change the MAC address of a network interface on Linux. Changing your MAC address can be useful for privacy testing, security research and network troubleshooting.

## Features

- Change the MAC address of a specified interface to a user-provided address.
- Generate a random, locally administered MAC address if none is provided.
- Displays the current and new MAC address for confirmation.
- Uses standard `ip link` commands; no external libraries required.

## Usage

> **Note:** You need root privileges to change MAC addresses. Use `sudo` when running this script.

Run the script with Python 3, specifying the network interface and optionally a MAC address:

```bash
sudo python3 mac_changer.py -i eth0 -m 00:11:22:33:44:55
```

To generate a random MAC address automatically, omit the `-m` flag:

```bash
sudo python3 mac_changer.py -i eth0
```

After running, the script will show your current and new MAC addresses.

## Disclaimer

This tool is provided for educational and authorized testing purposes only. Changing your MAC address may violate network policies or laws in your jurisdiction. Always ensure you have permission to modify network interfaces on the systems you use.
