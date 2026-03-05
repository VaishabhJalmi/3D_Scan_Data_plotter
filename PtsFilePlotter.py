import numpy as np
import open3d as o3d

# Load data (comma-separated)
data = np.loadtxt(r"C:\Users\sp1266\Desktop\Max_Gap_Scanner_Project\Reflector data for scanner\Reflector No 1\Readings taken on new scanner machine\Reflector_No_1_Reading_1.pts", delimiter=",")

# Extract X, Y, Z (skip first column)
points = data[:, 1:4]

# Create point cloud
pcd = o3d.geometry.PointCloud()
pcd.points = o3d.utility.Vector3dVector(points)

# Compute centroid
centroid = np.mean(points, axis=0)

# Compute bounding box
bbox = pcd.get_axis_aligned_bounding_box()
bbox.color = (1, 0, 0)  # red for visibility

# Print numeric results
print("Centroid:", np.round(centroid, 3))
print("Bounding box min:", np.round(bbox.get_min_bound(), 3))
print("Bounding box max:", np.round(bbox.get_max_bound(), 3))

# Show visualization
o3d.visualization.draw_geometries([pcd, bbox])
