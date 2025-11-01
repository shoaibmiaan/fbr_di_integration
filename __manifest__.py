# -*- coding: utf-8 -*-
{
    "name": "FBR Digital Invoicing",
    "summary": "Integrate Odoo with FBR Digital Invoicing (Pakistan). Built & supported by Solvio Advisors.",
    "description": """
FBR Digital Invoicing for Pakistan
==================================

Developed & supported by **Solvio Advisors**.

Recent Updates (v18.0.2.0.0)
----------------------------
• Enterprise-grade groundwork:
  - Background job queue for batch processing & retries
  - Hardened audit-log access model (read-only for users)
  - Correlation IDs, structured responses, and timing captured in services
• Compliance & DX improvements aligned with DI API v1.12

Key Capabilities
----------------
• Submit sales invoices to FBR DI (sandbox & production)
• Sync reference data (Provinces, UOM, HS Codes, Document Types, Transaction Types, SRO, SaleType→Rate, HS↔UOM, Registration Type)
• Validate partner registration and province in real-time
• Retry queue & audit logs
• Dashboard, reporting, and parameterized reference-sync wizard

Professional Services
---------------------
Need help with rollout, compliance validation, or custom flows?

• Email: hello@solvioadvisors.com
• Web: https://solvioadvisors.com

© 2025 Solvio Advisors. All rights reserved.
""",
    "version": "18.0.2.0.0",
    "category": "Accounting/EDI",
    "author": "Solvio Advisors",
    "website": "https://solvioadvisors.com",
    "license": "LGPL-3",
    "support": "hello@solvioadvisors.com",
    "maintainers": ["Solvio Advisors"],
    "contributors": ["Solvio Advisors Engineering Team"],

    "images": ["static/description/icon.png"],
    "icon": "static/description/icon.png",

    "depends": [
        "base",
        "web",
        "mail",
        "product",
        "account",
        "contacts",
    ],

    "external_dependencies": {
        "python": ["cryptography", "requests", "urllib3"]
    },

    # Frontend/backend assets (Odoo 18)
    "assets": {
        "web.assets_backend": [
            "fbr_di_integration/static/src/css/fbr_styles.css",
            "fbr_di_integration/static/src/css/fbr_dashboard.css",
            "fbr_di_integration/static/src/js/fbr_dashboard.js",
            "fbr_di_integration/static/src/js/fbr_progress.js",
            "fbr_di_integration/static/src/js/fbr_validation.js",
        ],
        "web.assets_qweb": [
            # add qweb templates here if you create any
        ],
    },

    # Load order: security → data → actions/views → integrations → reference views → wizards → reports → job views → menus → cron
    "data": [
        # --- Security ---
        "security/security_groups.xml",
        "security/fbr_groups.xml",
        "security/fbr_security_rules.xml",
        "security/ir.model.access.csv",

        # --- Data / defaults ---
        "data/fbr_sequence_data.xml",
        "data/fbr_config_defaults.xml",
        "data/fbr_reference_data.xml",

        # --- Core views & actions (define actions BEFORE menus) ---
        "views/core_views/fbr_config_views.xml",
        "views/core_views/fbr_audit_log_views.xml",
        "views/core_views/fbr_dashboard_views.xml",
        "views/core_views/fbr_submission_views.xml",
        "views/core_views/fbr_reference_data_views.xml",

        # --- Integration views (account/product/partner/company) ---
        "views/integration_views/account_move_views.xml",
        "views/integration_views/product_views.xml",
        "views/integration_views/res_company_views.xml",
        "views/integration_views/res_partner_views.xml",

        # --- Reference views (HS codes, etc.) ---
        "views/reference_views/fbr_hs_code_views.xml",

        # --- Wizards ---
        "views/wizard_views/bulk_submit_views.xml",
        "views/wizard_views/config_wizard_views.xml",
        "views/wizard_views/reference_param_wizard_views.xml",

        # --- Reports ---
        "views/reports/fbr_compliance_report.xml",
        "views/reports/fbr_invoice_report.xml",

        # --- Job Queue views + action (must come BEFORE menus because menus reference it) ---
        "views/core_views/fbr_job_queue_views.xml",

        # --- Menus (last so they can reference all actions above) ---
        "views/menus.xml",

        # --- Cron / automation ---
        "data/ir_cron_data.xml",
    ],

    # Hooks
    "post_init_hook": "post_init_hook",

    "installable": True,
    "application": True,
    "auto_install": False,
}
