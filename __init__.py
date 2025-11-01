# -*- coding: utf-8 -*-
from . import models
from . import wizards
from . import controllers

# --- Post-init hook (compatible with Odoo 18 and older styles) ---
from odoo import api, SUPERUSER_ID

def post_init_hook(arg1, registry=None):
    """
    Works with both call styles:
    - Odoo 18+: post_init_hook(env)
    - Older Odoo: post_init_hook(cr, registry)
    """
    # Build an Environment
    if registry is None:
        # Called with env (Odoo 18+)
        env = arg1
    else:
        # Called with cr, registry (older)
        cr = arg1
        env = api.Environment(cr, SUPERUSER_ID, {})

    # Don't let init conveniences block install
    try:
        FbrConfig = env['fbr.config']
        companies = env['res.company'].search([])

        for company in companies:
            # Skip if a config already exists for this company
            if FbrConfig.search([('company_id', '=', company.id)], limit=1):
                continue

            vals = {
                'company_id': company.id,
                # Use company's NTN if present, otherwise a placeholder
                'company_ntn': getattr(company, 'company_ntn', None) or '0449998',
                'environment': 'sandbox',
                'active': True,
            }

            # Optionally copy address fields if your model defines them
            for fname in ('company_street', 'company_city', 'company_province_id'):
                if fname in FbrConfig._fields and getattr(company, fname, False):
                    v = getattr(company, fname)
                    vals[fname] = v.id if hasattr(v, 'id') else v

            FbrConfig.create(vals)
    except Exception:
        # Swallow any errors here so the module still installs
        pass
