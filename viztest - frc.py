import nibabel as nib
import numpy as np
from vedo import Volume, Plotter

# Paths to your NIfTI files
nii_file1 = r"C:\Users\admin\anaconda_projects/MIIA/DATASET/004/combined_pelvis_parts_fractures_labeled.nii"
nii_file2 = r"C:\Users\admin\Downloads\dataset6_CLINIC_0001_mask_4label.nii"

def load_and_prepare_vedo_volume(nii_path):
    img = nib.load(nii_path)
    data = img.get_fdata()
    if data.max() != data.min():
        data_norm = 255 * (data - data.min()) / (data.max() - data.min())
    else:
        data_norm = data
    data_uint8 = data_norm.astype(np.uint8)
    return Volume(data_uint8)

# Prepare volumes
volume1 = load_and_prepare_vedo_volume(nii_file1)
volume2 = load_and_prepare_vedo_volume(nii_file2)

# Open both windows simultaneously using Plotter and interactive=False for setup
plt1 = Plotter(title='NIfTI Visualization 1', bg='black')
plt2 = Plotter(title='NIfTI Visualization 2', bg='black')

plt1.show(volume1, axes=1, resetcam=True, interactive=False)
plt2.show(volume2, axes=1, resetcam=True, interactive=False)

# Now start the event loop and keep both windows interactive
plt1.interactive().close()
plt2.interactive().close()
