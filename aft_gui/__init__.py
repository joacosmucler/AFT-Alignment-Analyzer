"""AFT Alignment Analyzer — GUI for Alignment by Fourier Transform (OakesLab)."""
import os

__version__ = "0.2.1"

# Use PySide6 even when PyQt6 is also installed: pyqtgraph and matplotlib pick
# their Qt binding from these. PySide6's Windows binaries are signed by The Qt
# Company, so Smart App Control lets them load (PyQt6's .pyd files are unsigned).
os.environ.setdefault("QT_API", "pyside6")
os.environ.setdefault("PYQTGRAPH_QT_LIB", "PySide6")
