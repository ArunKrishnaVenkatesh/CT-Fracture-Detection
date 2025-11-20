import nibabel as nib
import numpy as np
from vedo import Volume, show

# Path to your NIfTI file
nii_file = r"C:\Users\admin\anaconda_projects\MIIA\DATASET\combined\2combined_pelvis_parts_fractures_labeled.nii"  # Update this path accordingly

# Load the NIfTI file
img = nib.load(nii_file)
data = img.get_fdata()

# Normalize data to 0-255 for visualization
if data.max() != data.min():
    data_norm = 255 * (data - data.min()) / (data.max() - data.min())
else:
    data_norm = data
data_uint8 = data_norm.astype(np.uint8)

# Create vedo volume object
volume = Volume(data_uint8)

# Display the volume with an interactive window
show(volume, title='NIfTI Visualization', axes=1, bg='black', interactive=True)
