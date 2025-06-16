import os

files = [
    "main.py",
    "database/db_manager.py", "database/schema.sql", "database/migrations/initial.sql",
    "models/customer.py", "models/order.py", "models/inventory.py", "models/billing.py",
    "models/report.py", "models/online_order.py", "models/integration.py", "models/addon.py",
    "models/invoice.py", "models/gst_invoice.py", "models/vendor.py", "models/overdraft.py",
    "models/task.py", "models/sop.py", "models/template.py", "models/finance.py",
    "models/employee.py", "models/attendance.py", "models/payroll.py", "models/shift.py",
    "models/leave.py", "models/loan.py",
    "ui/main_window.ui",
    "ui/dialogs/add_customer_dialog.ui", "ui/dialogs/bill_payment_dialog.ui", "ui/dialogs/inventory_update_dialog.ui",
    "ui/dialogs/report_filter_dialog.ui", "ui/dialogs/online_order_dialog.ui", "ui/dialogs/settings_dialog.ui",
    "ui/dialogs/scan_invoice_dialog.ui", "ui/dialogs/vendor_payout_dialog.ui", "ui/dialogs/overdraft_status_dialog.ui",
    "ui/dialogs/gst_invoice_dialog.ui", "ui/dialogs/financial_overview_dialog.ui", "ui/dialogs/task_assignment_dialog.ui",
    "ui/dialogs/create_template_dialog.ui", "ui/dialogs/task_progress_dialog.ui", "ui/dialogs/employee_form_dialog.ui",
    "ui/dialogs/attendance_tracker_dialog.ui", "ui/dialogs/payroll_generator_dialog.ui",
    "ui/dialogs/shift_scheduler_dialog.ui", "ui/dialogs/leave_manager_dialog.ui", "ui/dialogs/loan_record_dialog.ui",
    "ui/components/dashboard_widget.py", "ui/components/billing_widget.py", "ui/components/inventory_widget.py",
    "ui/components/crm_widget.py", "ui/components/report_widget.py", "ui/components/integrations_widget.py",
    "ui/components/invoice_widget.py", "ui/components/overdraft_widget.py", "ui/components/task_manager_widget.py",
    "ui/components/admin_panel_widget.py", "ui/components/gst_summary_widget.py", "ui/components/finance_widget.py",
    "ui/components/hrms_widget.py", "ui/components/attendance_widget.py", "ui/components/payroll_widget.py",
    "ui/components/shift_widget.py",
    "logic/billing_manager.py", "logic/inventory_manager.py", "logic/report_generator.py", "logic/reservation_manager.py",
    "logic/crm_manager.py", "logic/online_order_manager.py", "logic/integration_manager.py", "logic/addon_manager.py",
    "logic/invoice_processor.py", "logic/tally_sync_manager.py", "logic/vendor_payout_manager.py",
    "logic/overdraft_manager.py", "logic/gst_calculator.py", "logic/finance_tracker.py", "logic/expense_manager.py",
    "logic/task_flow_manager.py", "logic/ai_review_engine.py", "logic/template_engine.py", "logic/attendance_manager.py",
    "logic/payroll_engine.py", "logic/shift_manager.py", "logic/leave_tracker.py", "logic/loan_manager.py",
    "assets/icons/hrms.png", "assets/icons/attendance.png", "assets/icons/payroll.png", "assets/icons/shifts.png",
    "assets/icons/leave.png", "assets/styles/themes.qss",
    "utils/export_tools.py", "utils/config.py", "utils/logger.py", "utils/email_utils.py", "utils/ocr_engine.py",
    "utils/biometric_sync.py", "utils/auth_roles.py",
    "services/zomato_service.py", "services/swiggy_service.py", "services/payment_gateway.py", "services/tally_connector.py",
    "services/petpooja_api.py", "services/gst_api_connector.py", "services/ai_validator_api.py", "services/biometric_device_api.py",
    "features/hrms_features/shift_policy.py", "features/hrms_features/salary_structure.py",
    "features/hrms_features/pf_esi_calculator.py", "features/hrms_features/tax_deductions.py",
    "features/hrms_features/leave_policy.py", "features/hrms_features/timesheet_auto_sync.py",
    "features/hrms_features/attendance_geo_fence.py",
    "marketplace/addon_base.py", "marketplace/addons/feedback_collector.py", "marketplace/addons/analytics_dashboard.py"
]

for file in files:
    dir_path = os.path.dirname(file)
    if dir_path:  # Only create directory if it's not empty
        os.makedirs(dir_path, exist_ok=True)
    open(file, "a").close()