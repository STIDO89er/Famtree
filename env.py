import sys
import site
import pip
import os

print("🔍 Python Executable:")
print(sys.executable)

print("\n📦 pip Version:")
print(pip.__version__)

print("\n📁 User Site-Packages Directory:")
print(site.getusersitepackages())

print("\n📁 Global Site-Packages Directories:")
for path in site.getsitepackages():
    print(path)

print("\n📁 sys.path (Import Search Paths):")
for p in sys.path:
    print(p)

print("\n🧪 pip Install Location:")
os.system("pip show pip")