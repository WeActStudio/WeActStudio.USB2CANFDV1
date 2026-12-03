#!/usr/bin/env python3

from device_under_test import DeviceUnderTest

# Tool to warn when the device does not run a DEBUG build.
# Many standard test cases use the test-mode commands (=, +, -, ~ etc.),
# which a release build rejects with BELL.

def main():
    dut = DeviceUnderTest()
    dut.open()
    dut.setup()
    dut.close()

    if dut.debug_build:
        print("DEBUG build detected")
    else:
        print("WARNING: The device does not run a DEBUG build.")
        print("WARNING: Test cases that use the test-mode commands (=, +, -, ~ etc.) will fail.")


if __name__ == "__main__":
    main()
