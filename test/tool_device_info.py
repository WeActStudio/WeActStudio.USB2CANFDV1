#!/usr/bin/env python3

from device_under_test import DeviceUnderTest

# Tool to print the version, serial number, unique ID and CAN information
# of the device (V, N, I, v, n and i),
# and to warn when the device does not run a DEBUG build.
# Many standard test cases use the test-mode commands (=, +, -, ~ etc.),
# which a release build rejects with BELL.

def main():
    dut = DeviceUnderTest()
    dut.open()
    dut.setup()

    for cmd in (b"V\r", b"N\r", b"I\r", b"v\r", b"n\r", b"i\r"):
        dut.send(cmd)
        print(dut.receive().decode(errors="replace").strip())

    dut.close()

    if not dut.debug_build:
        print("WARNING: The device does not run a DEBUG build.")
        print("WARNING: Test cases that use the test-mode commands (=, +, -, ~ etc.) will fail.")


if __name__ == "__main__":
    main()
