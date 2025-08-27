-- Snort 3 Configuration for DPI Dashboard

HOME_NET = '192.168.0.0/16,10.0.0.0/8,172.16.0.0/12'
EXTERNAL_NET = '!$HOME_NET'

detection = { enable_builtin_rules = true }
alert_json = { file = '/var/log/snort/alert.json' }

ips = {
    mode = inline,
    variables = default_variables,
    rules = [[
        include /usr/local/etc/snort/rules/snort3-community.rules
        include /usr/local/etc/snort/rules/local.rules
    ]]
}
