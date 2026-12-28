"""Launch the virtual computer's example program."""
import platform
import struct
import sys
import sysconfig


def main():
    if (
        sys.platform != "win32"
        or sys.implementation.name != "cpython"
        or sys.version_info[:2] != (3, 13)
        or struct.calcsize("P") != 8
        or platform.machine().lower() not in ("amd64", "x86_64")
        or sysconfig.get_config_var("Py_GIL_DISABLED")
    ):
        print("Requires standard CPython 3.13 (64-bit x86 Windows).")
        return 1

    try:
        import mem_rom as rom
    except ImportError as exc:
        print("Could not load mem_rom.pyd or mem_rem.pyd:", exc)
        return 1

    print("Virtual computer started.")
    print("Signed binary addition:  0011 + 0010 =", rom.plus("0011", "0010"))
    print("Signed binary subtraction: 0011 - 0010 =", rom.minus("0011", "0010"))
    print("Signed binary multiplication: 0011 * 0010 =", rom.multiply("0011", "0010"))
    # Add your own program here using rom.storeitem(), rom.getthing(), etc.
    return 0


if __name__ == "__main__":
    sys.exit(main())
