import trimesh

mesh = trimesh.creation.icosphere()

print("Volume:", mesh.volume)
print("Area:", mesh.area)
