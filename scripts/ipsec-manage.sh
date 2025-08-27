#!/bin/bash

# strongSwan IPSec Management Script

case "$1" in
    start)
        echo "🚀 Starting strongSwan IPSec..."
        sudo systemctl start strongswan-starter
        sudo ipsec restart
        sleep 5
        sudo ipsec status
        ;;

    stop)
        echo "⏹️ Stopping strongSwan IPSec..."
        sudo ipsec down cisco-switch-tunnel
        sudo systemctl stop strongswan-starter
        ;;

    status)
        echo "📊 strongSwan Status:"
        sudo systemctl status strongswan-starter --no-pager
        echo "🔗 IPSec Connections:"
        sudo ipsec status
        ;;

    test)
        echo "🧪 Testing IPSec Connection..."
        sudo ipsec checkconfig
        sudo ipsec status cisco-switch-tunnel
        ;;

    *)
        echo "strongSwan IPSec Management"
        echo "Usage: $0 {start|stop|status|test}"
        exit 1
        ;;
esac
