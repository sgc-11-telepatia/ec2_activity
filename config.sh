#!/bin/bash

sudo apt update
sudo apt install -y python3-pip python3-venv git

python3 -m venv venv
source ~/venv/bin/activate

git clone https://github.com/your-username/your-repo.git
cd ~/app

pip install -r requirements.txt

sudo cp fastapi.srv /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable fastapi.srv
sudo systemctl start fastapi.srv