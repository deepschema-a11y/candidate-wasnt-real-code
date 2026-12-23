"""usb.py - flags input devices that are not on the approved list.

usb.csv: host,vendor_id,product_id,class
"""
import csv
import sys

def unknown_inputs(rows, approved):
    return [(r["host"], f"{r['vendor_id']}:{r['product_id']}")
            for r in rows
            if r["class"] in ("keyboard", "mouse", "video")
            and f"{r['vendor_id']}:{r['product_id']}" not in approved]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for host, ident in unknown_inputs(csv.DictReader(f), set(sys.argv[2:])):
            print(host, ident)
