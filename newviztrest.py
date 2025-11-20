import os
import nibabel as nib
import numpy as np
from vedo import Volume, show

# Path should be to the actual .nii file (not a folder).
nii_file = 'C:/Users/admin/anaconda_projects/MIIA/DATASET/004/combined_pelvis_parts.nii'

if not os.path.isfile(nii_file):
    raise FileNotFoundError(f"File not found: {nii_file}")

print(f"Rendering: {os.path.basename(nii_file)}")
img = nib.load(nii_file)
data = img.get_fdata()

# If mask/integer data, skip normalization, else normalize and ensure uint8 for vedo
if np.issubdtype(data.dtype, np.integer) or np.array_equal(np.unique(data), [0, 1]):
    # For label or mask data (multi-label volume): keep as-is if values are small
    # Optional: scale to 0..255 if labels are not in [0,255], and cast to uint8
    if data.max() > 255:
        data = 255 * (data - data.min()) / (data.max() - data.min())
    data_uint8 = data.astype(np.uint8)
else:
    # For continuous CT: normalize to 0..255
    data_norm = 255 * (data - np.min(data)) / (np.max(data) - np.min(data)) if np.max(data) != np.min(data) else data
    data_uint8 = data_norm.astype(np.uint8)

volume = Volume(data_uint8)
show(volume, title=os.path.basename(nii_file), axes=1, bg='black')
