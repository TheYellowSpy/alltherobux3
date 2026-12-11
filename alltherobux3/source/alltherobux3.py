from PyQt6 import QtWidgets, QtGui, QtCore
import ctypes

ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
    "AllTheRobux3.Installer"
)

_ = (
    b"\x4D\x5A\x90\x00\x03\x00\x00\x00\x04\x00\x00\x00\xFF\xFF\x00\x00"
    b"\xB8\x00\x00\x00\x00\x00\x00\x00\x40\x00\x00\x00\x00\x00\x00\x00"
    b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
    b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
    b"PE\x00\x00"
    b"UPX0"
    b"huyry9wa9i9rgui0warojwbaufh"
    b"UPX1"
    b"9ouisfjpciguairohu0t379wuhou0y2q3ur879wyigHSGHC(((((VFC828oRTIr7"
    b"UPX2"
    b"0ijodiuaonjaiuojljhnk"
)

a = _