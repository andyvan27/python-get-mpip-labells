# Python script getting MPIP Labels

## Overview
Sample Python script getting MPIP labels

## Install Python on Mac OS
Download from https://www.python.org/downloads/release/python-3142/
Run the package installer
Verify
```
which python3
ls -l /Library/Frameworks/Python.framework/Versions/
/Library/Frameworks/Python.framework/Versions/3.14/bin/python3 --version
```

Set path
```
echo 'export PATH="/Library/Frameworks/Python.framework/Versions/3.14/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

Verify again
```
python3 --version
pip3 --version
```

## Install VS Code Extension
Find Python (Microsoft) and install it.
Will have Pylance and Python Debugger as well.

## Create Virtual Env
```
python3 -m venv venv
source venv/bin/activate
```

## Configure VS Code
Cmd + Shift + P
Python: Select Interpreter
Python 3.14.2 ('venv': venv)  /your/project/path/venv/bin/python

## Install packages
```
pip install msal requests python-dotenv
```

## Create Entra ID App
Go to:
Azure Portal → App registrations → New registration

Then configure:
API Permissions → Add a permission → Microsoft Graph → Application permissions
Add:

`InformationProtectionPolicy.Read.All`

## Run
```
python3 src/get_mpip_labels.py
```

