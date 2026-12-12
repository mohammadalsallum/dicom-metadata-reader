import sys
from pathlib import Path
import pydicom
from pydicom.data import get_testdata_file

FIELDS = [
    ("Modality", "Modality"),
    ("Study Date", "StudyDate"),
    ("Series Description", "SeriesDescription"),
    ("Manufacturer", "Manufacturer"),
    ("Rows", "Rows"),
    ("Columns", "Columns"),
]

def summarize(path):
    ds = pydicom.dcmread(path)
    print(f"File: {Path(path).name}")
    for label, tag in FIELDS:
        print(f"  {label}: {ds.get(tag, 'N/A')}")

if len(sys.argv) > 1:
    files = sorted(Path(sys.argv[1]).glob("*.dcm"))
else:
    files = [get_testdata_file("CT_small.dcm"), get_testdata_file("MR_small.dcm")]

for f in files:
    summarize(f)
