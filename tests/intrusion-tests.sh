#!/bin/bash

echo "🔴 INTRUSION TESTING SUITE"
echo "=========================="

# Install testing tools
sudo apt install -y nmap curl

# Network reconnaissance
echo "🔍 Testing Network Reconnaissance Detection..."
nmap -sS -p 1-1000 127.0.0.1 > /dev/null 2>&1 &

# Web application attacks  
echo "🌐 Testing Web Attack Detection..."
curl -s "http://httpbin.org/get?id=1' OR '1'='1" > /dev/null &

echo "⏰ Waiting for DPI systems to process attacks..."
sleep 30

echo "✅ Intrusion testing complete!"
echo "📊 Check your dashboard for detected threats"
