#!/usr/bin/env python3

import sys
import usb.core
import usb.util

USB_VENDOR = 0x1532
USB_PRODUCT = 0x0293

USB_REQUEST_TYPE = 0x21
USB_REQUEST = 0x09
USB_VALUE = 0x0300
USB_INDEX = 0x2
USB_INTERFACE = 2

USB_BUFFER = b"\x00\x00\x00\x00\x00\x02\x00\x04\x02\x00\x00\x00\x00\x00\
\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\
\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\
\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\
\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x04\x00"

device = usb.core.find(
    idVendor=USB_VENDOR,
    idProduct=USB_PRODUCT,
)

if device is None:
    sys.exit("BlackWidow not found.")

detached_here = False
claimed_here = False

try:
    try:
        if device.is_kernel_driver_active(USB_INTERFACE):
            device.detach_kernel_driver(USB_INTERFACE)
            detached_here = True
    except (NotImplementedError, usb.core.USBError):
        # The backend may not support querying kernel-driver status.
        pass

    usb.util.claim_interface(device, USB_INTERFACE)
    claimed_here = True

    written = device.ctrl_transfer(
        USB_REQUEST_TYPE,
        USB_REQUEST,
        USB_VALUE,
        USB_INDEX,
        USB_BUFFER,
    )

    if written != len(USB_BUFFER):
        sys.exit(
            f"Short write: sent {written} of {len(USB_BUFFER)} bytes"
        )

    print("Configured BlackWidow.")

except usb.core.USBError as error:
    sys.exit(f"USB error: {error}")

finally:
    if claimed_here:
        try:
            usb.util.release_interface(device, USB_INTERFACE)
        except usb.core.USBError as error:
            print(f"Warning: could not release interface: {error}",
                  file=sys.stderr)

    if detached_here:
        try:
            device.attach_kernel_driver(USB_INTERFACE)
        except usb.core.USBError as error:
            print(f"Warning: could not reattach kernel driver: {error}",
                  file=sys.stderr)

    usb.util.dispose_resources(device)