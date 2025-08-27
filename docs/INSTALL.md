# Installation Guide

## Prerequisites

- Ubuntu 22.04 LTS cloud instance
- Cisco Catalyst 9300X switch with DNA licenses  
- Basic networking knowledge

## Step-by-Step Installation

### 1. Prepare Cloud Instance

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Clone repository
git clone <your-repo-url>
cd cost-efficient-dpi-sme
```

### 2. Configure Environment

```bash
# Copy configuration template
cp configs/templates/config.env.example config.env

# Edit configuration with your values
nano config.env
```

### 3. Deploy System

```bash
# Run deployment
chmod +x scripts/deploy.sh
./scripts/deploy.sh
```

### 4. Configure IPSec

```bash
# Copy strongSwan configurations
sudo cp configs/cloud/strongswan/ipsec.conf /etc/ipsec.conf
sudo cp configs/cloud/strongswan/ipsec.secrets /etc/ipsec.secrets
sudo chmod 600 /etc/ipsec.secrets

# Start IPSec tunnel
./scripts/ipsec-manage.sh start
```

### 5. Start Dashboard

```bash
cd dashboard
source venv/bin/activate
python app.py
```

## Troubleshooting

**Services not starting:**
```bash
sudo journalctl -u strongswan-starter -f
```

**Dashboard not accessible:**
```bash
cd dashboard
source venv/bin/activate
python app.py
```

**Generate test logs:**
```bash
./scripts/live-log-generator.py
```

## Validation

```bash
# Test IPSec
./scripts/ipsec-manage.sh status

# Run intrusion tests
./tests/intrusion-tests.sh

# Check dashboard API
curl http://localhost:5000/api/dashboard-stats
```
