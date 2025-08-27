#!/bin/bash

echo "🛡️ DEPLOYING COST-EFFICIENT DPI SYSTEM"
echo "======================================="

# Load configuration
if [ -f "config.env" ]; then
    source config.env
else
    echo "❌ Configuration file not found. Please copy configs/templates/config.env.example to config.env and update it."
    exit 1
fi

# Install dependencies
echo "📦 Installing dependencies..."
sudo apt update && sudo apt upgrade -y
sudo apt install -y \
    build-essential autoconf automake libtool \
    libpcap-dev libssl-dev libcurl4-openssl-dev \
    zlib1g-dev python3-dev python3-pip \
    nginx python3-venv strongswan

# Setup dashboard
echo "📊 Setting up dashboard..."
cd dashboard
python3 -m venv venv
source venv/bin/activate
pip install flask gunicorn

echo "✅ Basic setup complete! Follow installation guide in docs/"
