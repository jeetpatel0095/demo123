FROM odoo:19.0
USER root
COPY ml_engine /tmp/stocksense_ml
RUN python3 -m pip install --no-cache-dir --break-system-packages /tmp/stocksense_ml \
    && rm -rf /tmp/stocksense_ml
USER odoo
