# Installing python virtual environment
sudo apt install python3.14-venv

# Creating environment (name: .venv)
python3 -m venv .venv

# Activating he environment
Windows: source .venv/Scripts/activate
Mac & Linux: source .venv/bin/activate

# Dependency installation (compile-requirements.sh)
echo "psutil" >> requirements.in
pip-compile requirements.in
pip install -r requirements.txt

# Disable environment
deactivate
