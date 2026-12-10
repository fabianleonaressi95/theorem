# filename: read_readme.py
readme_path = "/home/fabianleo/RepoMaster/coding/stblo5/1796910670_1066802/theorem/README.md"
with open(readme_path, "r", encoding="utf-8") as f:
    print(f.read()[:3000]) # Print first 3000 chars