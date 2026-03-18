FROM odoo:17.0

USER root

RUN mkdir -p /mnt/extra-addons /etc/odoo

COPY ./config/odoo.conf /etc/odoo/odoo.conf

RUN chown -R odoo:odoo /mnt/extra-addons /etc/odoo

USER odoo

CMD ["odoo", "-c", "/etc/odoo/odoo.conf"]