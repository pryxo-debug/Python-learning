# 00 — Setup and Python workflow

Python is an interpreted, general-purpose language. A Python source file normally ends in `.py`.

## Install and verify
Install Python 3.11 or newer from python.org. In a terminal:
```bash
python --version
python -c "print('Hello, Python!')"
```
On some systems use `python3` instead of `python`.

## First script
```python
def main():
    print("Hello, world!")

if __name__ == "__main__":
    main()
```

## Virtual environments
```bash
python -m venv .venv
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
# macOS/Linux
source .venv/bin/activate
python -m pip install --upgrade pip
```

A virtual environment keeps project dependencies separate. Do not commit the environment folder.
