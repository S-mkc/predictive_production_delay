app_name = "predictive_production_delay"
app_title = "Predictive Production Delay"
app_publisher = "Mukesh Chaudhary"
app_description = "Predictive Production Delay Alert System"
app_email = "mkchaudhary4390@gmail.com"
app_license = "mit"

# Apps
# ------------------
after_install = "predictive_production_delay.install.add_custom_fields"

before_uninstall = "predictive_production_delay.install.remove_custom_fields"

scheduler_events = {
    "daily": ["predictive_production_delay.tasks.predict_all_production_orders"]
}

app_include_js = ["/assets/predictive_production_delay/js/production_order_list.js"]
# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "predictive_production_delay",
# 		"logo": "/assets/predictive_production_delay/logo.png",
# 		"title": "Predictive Production Delay",
# 		"route": "/predictive_production_delay",
# 		"has_permission": "predictive_production_delay.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/predictive_production_delay/css/predictive_production_delay.css"
# app_include_js = "/assets/predictive_production_delay/js/predictive_production_delay.js"

# include js, css files in header of web template
# web_include_css = "/assets/predictive_production_delay/css/predictive_production_delay.css"
# web_include_js = "/assets/predictive_production_delay/js/predictive_production_delay.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "predictive_production_delay/public/scss/website"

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
# app_include_icons = "predictive_production_delay/public/icons.svg"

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

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "predictive_production_delay.utils.jinja_methods",
# 	"filters": "predictive_production_delay.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "predictive_production_delay.install.before_install"
# after_install = "predictive_production_delay.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "predictive_production_delay.uninstall.before_uninstall"
# after_uninstall = "predictive_production_delay.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "predictive_production_delay.utils.before_app_install"
# after_app_install = "predictive_production_delay.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "predictive_production_delay.utils.before_app_uninstall"
# after_app_uninstall = "predictive_production_delay.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "predictive_production_delay.notifications.get_notification_config"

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

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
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
# 		"predictive_production_delay.tasks.all"
# 	],
# 	"daily": [
# 		"predictive_production_delay.tasks.daily"
# 	],
# 	"hourly": [
# 		"predictive_production_delay.tasks.hourly"
# 	],
# 	"weekly": [
# 		"predictive_production_delay.tasks.weekly"
# 	],
# 	"monthly": [
# 		"predictive_production_delay.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "predictive_production_delay.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "predictive_production_delay.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "predictive_production_delay.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["predictive_production_delay.utils.before_request"]
# after_request = ["predictive_production_delay.utils.after_request"]

# Job Events
# ----------
# before_job = ["predictive_production_delay.utils.before_job"]
# after_job = ["predictive_production_delay.utils.after_job"]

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
# 	"predictive_production_delay.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

