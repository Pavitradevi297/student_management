app_name = "it_helpdesk"
app_title = "IT Helpdesk"
app_publisher = "Pavitradevi"
app_description = "Project 7"
app_email = "pavitradevi297@gmail.com"
app_license = "mit"

doc_events = {
    "User": {
            "validate": "it_helpdesk.it_helpdesk.doctype.test.test.custom_logic"
        },

    "*": {
        "on_update": "it_helpdesk.config.events.on_update",
    
        "before_validate": "it_helpdesk.config.events.before_validate",
        "before_save": "it_helpdesk.config.events.before_save",
        "after_insert": "it_helpdesk.config.events.after_insert",
            "before_insert": "it_helpdesk.config.events.before_insert",
        "before_rename": "it_helpdesk.config.events.before_rename",
        "after_rename": "it_helpdesk.config.events.after_rename",
        "before_submit": "it_helpdesk.config.events.before_submit",
        "on_submit": "it_helpdesk.config.events.on_submit",
        "before_cancel": "it_helpdesk.config.events.before_cancel",
        "on_cancel": "it_helpdesk.config.events.on_cancel",
        "before_discard": "it_helpdesk.config.events.before_discard",
        "on_discard": "it_helpdesk.config.events.on_discard",
        "on_trash": "it_helpdesk.config.events.on_trash",
        "after_delete": "it_helpdesk.config.events.after_delete",
        "before_update_after_submit": "it_helpdesk.config.events.before_update_after_submit",
        "on_update_after_submit": "it_helpdesk.config.events.on_update_after_submit",
        "before_print": "it_helpdesk.config.events.before_print",
        "on_payment_authorized": "it_helpdesk.config.events.on_payment_authorized",
        "on_payment_paid": "it_helpdesk.config.events.on_payment_paid",
        "on_payment_failed": "it_helpdesk.config.events.on_payment_failed",
        "on_payment_charge_processed": "it_helpdesk.config.events.on_payment_charge_processed",
        "on_payment_mandate_charge_processed": "it_helpdesk.config.events.on_payment_mandate_charge_processed",
        "on_payment_mandate_acquisition_processed": "it_helpdesk.config.events.on_payment_mandate_acquisition_processed",
    }
}

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "it_helpdesk",
# 		"logo": "/assets/it_helpdesk/logo.png",
# 		"title": "IT Helpdesk",
# 		"route": "/it_helpdesk",
# 		"has_permission": "it_helpdesk.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/it_helpdesk/css/it_helpdesk.css"
# app_include_js = "/assets/it_helpdesk/js/it_helpdesk.js"

# include js, css files in header of web template
# web_include_css = "/assets/it_helpdesk/css/it_helpdesk.css"
# web_include_js = "/assets/it_helpdesk/js/it_helpdesk.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "it_helpdesk/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "it_helpdesk/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "it_helpdesk.utils.jinja_methods",
# 	"filters": "it_helpdesk.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "it_helpdesk.install.before_install"
# after_install = "it_helpdesk.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "it_helpdesk.uninstall.before_uninstall"
# after_uninstall = "it_helpdesk.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "it_helpdesk.utils.before_app_install"
# after_app_install = "it_helpdesk.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "it_helpdesk.utils.before_app_uninstall"
# after_app_uninstall = "it_helpdesk.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "it_helpdesk.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "it_helpdesk.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"it_helpdesk.tasks.all"
# 	],
# 	"daily": [
# 		"it_helpdesk.tasks.daily"
# 	],
# 	"hourly": [
# 		"it_helpdesk.tasks.hourly"
# 	],
# 	"weekly": [
# 		"it_helpdesk.tasks.weekly"
# 	],
# 	"monthly": [
# 		"it_helpdesk.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "it_helpdesk.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "it_helpdesk.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "it_helpdesk.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "it_helpdesk.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["it_helpdesk.utils.before_request"]
# after_request = ["it_helpdesk.utils.after_request"]

# Job Events
# ----------
# before_job = ["it_helpdesk.utils.before_job"]
# after_job = ["it_helpdesk.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"it_helpdesk.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

# other hooks

fixtures = ["Client Script"]
