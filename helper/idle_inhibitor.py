"""Hold Omarchy's idle inhibitor until this process or its parent exits."""

import sys

from gi.repository import Gio, GLib


def main():
    name = "org.freedesktop.ScreenSaver"
    try:
        bus = Gio.bus_get_sync(Gio.BusType.SESSION, None)
        bus.call_sync(
            name, "/org/freedesktop/ScreenSaver", name, "Inhibit",
            GLib.Variant("(ss)", ("Wispr Flow", "Dictation and paste")),
            GLib.VariantType.new("(u)"), Gio.DBusCallFlags.NO_AUTO_START, 1000, None,
        )
    except GLib.Error as error:
        # Older Omarchy versions may have no ScreenSaver service.
        if not error.matches(Gio.dbus_error_quark(), Gio.DBusError.SERVICE_UNKNOWN):
            print(error.message, file=sys.stderr)
        return

    # Omarchy drops the hold when this unique D-Bus name disconnects. The
    # pipe also closes on shell death, even if the shell can't stop its child.
    while sys.stdin.buffer.read(4096):
        pass


if __name__ == "__main__":
    main()
