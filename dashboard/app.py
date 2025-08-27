from flask import Flask, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

class LiveLogParser:
    def __init__(self):
        self.mercury_log_path = '/var/log/mercury/mercury.json'
        self.snort_alert_path = '/var/log/snort/alert.json'

    def parse_mercury_logs(self, limit=100):
        logs = []
        try:
            if os.path.exists(self.mercury_log_path):
                with open(self.mercury_log_path, 'r') as f:
                    lines = f.readlines()
                    for line in lines[-limit:]:
                        try:
                            data = json.loads(line.strip())
                            log_entry = {
                                'timestamp': data.get('timestamp', datetime.now().isoformat()),
                                'source_ip': self.anonymize_ip(data.get('src_ip', 'unknown')),
                                'destination_ip': self.anonymize_ip(data.get('dst_ip', 'unknown')),
                                'protocol': data.get('protocol', 'unknown'),
                                'application': self.extract_application(data),
                                'threat_score': data.get('threat_score', 0),
                                'severity': self.determine_severity(data),
                                'description': self.extract_description(data)
                            }
                            logs.append(log_entry)
                        except json.JSONDecodeError:
                            continue
        except Exception as e:
            print(f"Error parsing Mercury logs: {e}")

        return logs

    def parse_snort_logs(self, limit=100):
        logs = []
        try:
            if os.path.exists(self.snort_alert_path):
                with open(self.snort_alert_path, 'r') as f:
                    lines = f.readlines()
                    for line in lines[-limit:]:
                        try:
                            data = json.loads(line.strip())
                            log_entry = {
                                'timestamp': data.get('timestamp', datetime.now().isoformat()),
                                'rule_id': str(data.get('gid', '1')) + ':' + str(data.get('sid', '0')),
                                'source_ip': self.anonymize_ip(data.get('src_addr', 'unknown')),
                                'destination_ip': self.anonymize_ip(data.get('dest_addr', 'unknown')),
                                'source_port': str(data.get('src_port', '')),
                                'destination_port': str(data.get('dest_port', '')),
                                'protocol': data.get('proto', 'unknown').upper(),
                                'severity': self.priority_to_severity(data.get('priority', 3)),
                                'message': data.get('msg', 'Snort Alert'),
                                'classification': data.get('class', 'unknown')
                            }
                            logs.append(log_entry)
                        except json.JSONDecodeError:
                            continue
        except Exception as e:
            print(f"Error parsing Snort logs: {e}")

        return logs

    def anonymize_ip(self, ip):
        if ip == 'unknown' or not ip:
            return 'unknown'

        if ip.startswith('192.168.'):
            return 'LAN-' + ip.split('.')[-1]
        elif ip.startswith('10.'):
            return 'PRIVATE-' + ip.split('.')[-1]
        elif ip.startswith('172.'):
            return 'VPC-' + ip.split('.')[-1]
        else:
            return 'EXTERNAL-' + ip.split('.')[-1]

    def extract_application(self, data):
        fingerprints = data.get('fingerprints', {})
        if 'tls' in fingerprints:
            return fingerprints['tls'].get('server_name', 'unknown')
        return data.get('application', 'unknown')

    def extract_description(self, data):
        analysis = data.get('analysis', {})
        if analysis:
            return f"Live DPI Analysis: {analysis.get('process', 'traffic_monitoring')}"
        return "Live network monitoring"

    def determine_severity(self, data):
        threat_score = data.get('threat_score', 0)
        if threat_score >= 80:
            return 'critical'
        elif threat_score >= 60:
            return 'high'
        elif threat_score >= 30:
            return 'medium'
        elif threat_score >= 10:
            return 'low'
        else:
            return 'info'

    def priority_to_severity(self, priority):
        if priority <= 1:
            return 'critical'
        elif priority <= 2:
            return 'high'
        elif priority <= 3:
            return 'medium'
        else:
            return 'low'

log_parser = LiveLogParser()

@app.route('/')
def index():
    try:
        with open('index.html', 'r') as f:
            return f.read()
    except:
        return "<h1>Dashboard Loading...</h1><p>Please wait while the dashboard initializes.</p>"

@app.route('/api/dashboard-stats')
def dashboard_stats():
    mercury_logs = log_parser.parse_mercury_logs(limit=1000)
    snort_logs = log_parser.parse_snort_logs(limit=1000)

    all_logs = mercury_logs + snort_logs
    severity_counts = {'critical': 0, 'high': 0, 'medium': 0, 'low': 0, 'info': 0}

    for log in all_logs:
        severity = log.get('severity', 'info')
        if severity in severity_counts:
            severity_counts[severity] += 1

    total_threats = severity_counts['critical'] + severity_counts['high'] + severity_counts['medium']

    return jsonify({
        'total_threats': total_threats,
        'critical_threats': severity_counts['critical'],
        'high_threats': severity_counts['high'],
        'medium_threats': severity_counts['medium'],
        'low_threats': severity_counts['low'],
        'packets_analyzed': len(all_logs),
        'last_update': datetime.now().isoformat()
    })

@app.route('/api/mercury-logs')
def mercury_logs():
    logs = log_parser.parse_mercury_logs()
    return jsonify({'logs': logs})

@app.route('/api/snort-logs')
def snort_logs():
    logs = log_parser.parse_snort_logs()
    return jsonify({'logs': logs})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
