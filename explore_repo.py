# filename: explore_repo.py
import os

work_dir = "/home/fabianleo/RepoMaster/coding/stblo5/1796910670_1066802"
print("Directory contents:")
for root, dirs, files in os.walk(work_dir):
    for file in files:
        print(os.path.join(root, file))