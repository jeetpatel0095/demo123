#!/bin/sh
set -eu

: "${ODOO_MASTER_PASSWORD:?Set ODOO_MASTER_PASSWORD}"
: "${HOST:=db}"
: "${PORT:=5432}"
: "${USER:=odoo}"
: "${PASSWORD:?Set PASSWORD}"

cat > /tmp/stocksense-odoo.conf <<EOF
[options]
addons_path = /mnt/extra-addons,/usr/lib/python3/dist-packages/odoo/addons
admin_passwd = ${ODOO_MASTER_PASSWORD}
db_host = ${HOST}
db_port = ${PORT}
db_user = ${USER}
db_password = ${PASSWORD}
http_port = 8069
proxy_mode = True
EOF

if [ "${1:-}" = "odoo" ]; then
    shift
fi

exec /entrypoint.sh odoo -c /tmp/stocksense-odoo.conf "$@"
