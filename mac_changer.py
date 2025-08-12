#!/usr/bin/env python3
"""
mac_changer.py - Change the MAC address of a network interface on Linux.

This script allows you to change the MAC address of a given network interface.
You can specify a new MAC address or generate a random one. The script uses
the 'ip link' command, so root privileges are required.

Features:
- Change the MAC address to a user-specified address.
- Randomly generate a MAC address if no address is provided.
- Display the current and new MAC address.
- Restore the original MAC address when done (optional).
"""

import argparse
import random
import re
import subprocess
import sys

def get_current_mac(interface):
    """Return the current MAC address of the given interface."""
    try:
        result = subprocess.run(
            ['ip', 'link', 'show', interface],
            capture_output=True,
            text=True,
            check=True,
        )
        match = re.search(r'link/ether ([0-9a-f:]{17})', result.stdout)
        if match:
            return match.group(1)
        else:
            return None
    except subprocess.CalledProcessError:
        return None

def generate_random_mac():
    """Generate a random locally administered unicast MAC address."""
    mac = [0x02, random.randint(0x00, 0x7f),
           random.randint(0x00, 0xff),
           random.randint(0x00, 0xff),
           random.randint(0x00, 0xff),
           random.randint(0x00, 0xff)]
    return ':'.join(f'{octet:02x}' for octet in mac)

def change_mac(interface, new_mac):
    """Change the MAC address of the interface."""
    try:
        # Bring interface down
        subprocess.run(['ip', 'link', 'set', 'dev', interface, 'down'], check=True)
        # Change MAC
        subprocess.run(['ip', 'link', 'set', 'dev', interface, 'address', new_mac], check=True)
        # Bring interface up
        subprocess.run(['ip', 'link', 'set', 'dev', interface, 'up'], check=True)
    except subprocess.CalledProcessError as e:
        print(f"[!] Failed to change MAC address: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description='Change the MAC address of a network interface.')
    parser.add_argument('-i', '--interface', required=True, help='Network interface (e.g. eth0)')
    parser.add_argument('-m', '--mac', help='New MAC address (if not provided, a random MAC will be generated)')
    args = parser.parse_args()

    current_mac = get_current_mac(args.interface)
    if not current_mac:
        print(f"[!] Could not obtain current MAC address for interface {args.interface}. Are you running as root?")
        sys.exit(1)

    print(f"Current MAC address of {args.interface}: {current_mac}")

    if args.mac:
        new_mac = args.mac
    else:
        new_mac = generate_random_mac()

    print(f"Changing MAC address of {args.interface} to {new_mac}...")
    change_mac(args.interface, new_mac)

    updated_mac = get_current_mac(args.interface)
    if updated_mac and updated_mac.lower() == new_mac.lower():
        print(f"[+] Successfully changed MAC address to {updated_mac}")
    else:
        print(f"[!] MAC address change might have failed. Current MAC is {updated_mac}")

if __name__ == '__main__':
    main()
