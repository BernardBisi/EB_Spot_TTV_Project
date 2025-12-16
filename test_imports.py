# test_imports.py
import sys
import os

# Make sure src is in the Python path
src_path = os.path.join(os.path.dirname(__file__), "src")
if src_path not in sys.path:
    sys.path.insert(0, src_path)

# Try importing utilities
try:
    from utils.io_tools import load_fits_lc, ensure_dir
    from utils.eclipse_tools import identify_eclipse_windows
    print("✅ Utils imported successfully!")
except ImportError as e:
    print("❌ Failed to import utils:", e)

# Try importing pipeline scripts
try:
    from pipeline.preprocess_lc import preprocess_lightcurve
    from pipeline.extract_slope_ttv import measure_local_slope, measure_ttv
    print("✅ Pipeline modules imported successfully!")
except ImportError as e:
    print("❌ Failed to import pipeline modules:", e)

