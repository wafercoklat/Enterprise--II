{
    "name": "My Apps",
    "summary": "ERP Final Applications",
    "description": """
        1. Fico
        2. Inventory
        3. Master
        4. Invoicing
    """,
    "author": "Athena",
    "category": "ERP System",
    "version": "18.0.0.1",
    "depends": [
        "base",
        "web",
        "mail",
    ],
    "data": [
        "security/ir_group.xml",
        "security/ir.model.access.csv",
        # === MANAGEMENT ===
        "view/mt_company/form.xml",
        "view/mt_user/list.xml",
        "view/mt_user/form.xml",
        "view/mt_user/action.xml",
        "view/mt_branch/list.xml",
        "view/mt_branch/form.xml",
        "view/mt_branch/action.xml",
        "view/mt_sequence/list.xml",
        "view/mt_sequence/form.xml",
        "view/mt_sequence/action.xml",
        "view/master/ic_item.xml",
        # === MANAGEMENT ===
        # === MASTER ===
        # "view/ic_uom/list.xml",
        # "view/ic_uom/form.xml",
        # "view/ic_uom/action.xml",
        # === MASTER ===
        # === ACCOUNT PAYABLE ===
        # "view/ap_purchase_order/list.xml",
        # "view/ap_purchase_order/form.xml",
        # "view/ap_purchase_order/action.xml",
        # === ACCOUNT PAYABLE ===
        
        # === CRM ===
        "view/master/crm_stage.xml",
        "view/master/crm_transportation_mode.xml",
        
        "view/crms_lead/list.xml",
        "view/crms_lead/form.xml",
        "view/crms_lead/action.xml",
        
        "view/crms_account/list.xml",
        "view/crms_account/form.xml",
        "view/crms_account/action.xml",
        
        "view/crms_inquiry/list.xml",
        "view/crms_inquiry/form.xml",
        "view/crms_inquiry/action.xml",
        "print/inquiry/template.xml",
        "print/inquiry/print.xml",
        
        "view/crms_quotation/list.xml",
        "view/crms_quotation/form.xml",
        "view/crms_quotation/action.xml",
        
        "view/crms_task/list.xml",
        "view/crms_task/form.xml",
        "view/crms_task/action.xml",
        
        "view/crms_activity/list.xml",
        "view/crms_activity/form.xml",
        "view/crms_activity/action.xml",
        # === CRM ===
        
        "view/menu.xml",
    ],
    "assets": {
        "web.assets_backend": [
            # "apps/static/src/css/style.css",
            "apps/static/src/js/inquiry/print.js"
        ],
    },
    "installable": True,
    "application": True,
    "auto_install": False,
    "license": "LGPL-3",
}
