#!/usr/bin/env python3

import sys

import usb.core
import usb.util

USB_VENDOR = 0x1532
USB_PRODUCT = 0x0293

USB_REQUEST_TYPE = 0x21
USB_REQUEST = 0x09
USB_VALUE = 0x0300
USB_INDEX = 0x02
USB_INTERFACE = 2
USB_TIMEOUT_MS = 5000

USB_BUFFER = (
    b"\x00\x00\x00\x00\x00\x02\x00\x04\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00"
    b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
    b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
    b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
    b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x04\x00"
)

assert len(USB_BUFFER) == 90


def main() -> int:
    device = usb.core.find(
        idVendor=USB_VENDOR,
        idProduct=USB_PRODUCT,
    )
    if device is None:
        print("BlackWidow not found.", file=sys.stderr)
        return 1

    detached_here = False
    claimed_here = False
    failed = False

    try:
        try:
            driver_active = device.is_kernel_driver_active(USB_INTERFACE)
        except NotImplementedError:
            driver_active = False

        if driver_active:
            device.detach_kernel_driver(USB_INTERFACE)
            detached_here = True

        usb.util.claim_interface(device, USB_INTERFACE)
        claimed_here = True

        written = device.ctrl_transfer(
            USB_REQUEST_TYPE,
            USB_REQUEST,
            USB_VALUE,
            USB_INDEX,
            USB_BUFFER,
            timeout=USB_TIMEOUT_MS,
        )

        if written != len(USB_BUFFER):
            print(
                f"Short write: sent {written} of {len(USB_BUFFER)} bytes",
                file=sys.stderr,
            )
            failed = True
        else:
            print("Configured BlackWidow.")

    except usb.core.USBError as error:
        print(f"USB error: {error}", file=sys.stderr)
        failed = True

    finally:
        if claimed_here:
            try:
                usb.util.release_interface(device, USB_INTERFACE)
            except usb.core.USBError as error:
                print(
                    f"Warning: could not release interface: {error}",
                    file=sys.stderr,
                )
                failed = True

        if detached_here:
            try:
                device.attach_kernel_driver(USB_INTERFACE)
            except usb.core.USBError as error:
                print(
                    f"Warning: could not reattach kernel driver: {error}",
                    file=sys.stderr,
                )
                failed = True

        try:
            usb.util.dispose_resources(device)
        except usb.core.USBError as error:
            print(f"Warning: could not dispose USB resources: {error}",
                  file=sys.stderr)
            failed = True

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())