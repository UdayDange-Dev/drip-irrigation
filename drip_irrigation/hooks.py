app_name = "drip_irrigation"
app_title = "Drip Irrigation"
app_publisher = "Sanvidhi Tech Pvt Ltd"
app_description = "Drip Irrigation Design, Survey, Quotation and Project Management"
app_email = "erp@agrismartfarm.in"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "drip_irrigation",
# 		"logo": "/assets/drip_irrigation/logo.png",
# 		"title": "Drip Irrigation",
# 		"route": "/drip_irrigation",
# 		"has_permission": "drip_irrigation.api.permission.has_app_permission",
# 	}
# ]

# The dock, the rail down the left of the desk, is a document rather than a hook. Author it in
# Manage Dock on a developer-mode site and press Export to App, and it is written to
# `drip_irrigation/dock/drip_irrigation/drip_irrigation.json` for git to carry. An app that ships none has no
# rail: its sidebar gets a switcher in the header instead.
#
# A companion app, one that extends a host app rather than standing on its own, says so with
# `mount_on` on that same record, and its entries are appended to the host's rail. Mounting keeps
# the companion off the apps screen, so it takes precedence over any add_to_apps_screen above.

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/drip_irrigation/css/drip_irrigation.css"
# app_include_js = "/assets/drip_irrigation/js/drip_irrigation.js"

# include js, css files in header of web template
# web_include_css = "/assets/drip_irrigation/css/drip_irrigation.css"
# web_include_js = "/assets/drip_irrigation/js/drip_irrigation.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "drip_irrigation/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_kanban_js = {"doctype" : "public/js/doctype_kanban.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "drip_irrigation/public/icons.svg"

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
# 	"methods": "drip_irrigation.utils.jinja_methods",
# 	"filters": "drip_irrigation.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "drip_irrigation.install.before_install"
# after_install = "drip_irrigation.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "drip_irrigation.uninstall.before_uninstall"
# after_uninstall = "drip_irrigation.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "drip_irrigation.utils.before_app_install"
# after_app_install = "drip_irrigation.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "drip_irrigation.utils.before_app_uninstall"
# after_app_uninstall = "drip_irrigation.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "drip_irrigation.build.after_build"

# To hook into the build process of other apps
# The list of apps being built is passed as an argument

# after_app_build = "drip_irrigation.build.after_app_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "drip_irrigation.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["drip_irrigation.search.awesomebar_results"]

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
# 		"drip_irrigation.tasks.all"
# 	],
# 	"daily": [
# 		"drip_irrigation.tasks.daily"
# 	],
# 	"hourly": [
# 		"drip_irrigation.tasks.hourly"
# 	],
# 	"weekly": [
# 		"drip_irrigation.tasks.weekly"
# 	],
# 	"monthly": [
# 		"drip_irrigation.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "drip_irrigation.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "drip_irrigation.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "drip_irrigation.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "drip_irrigation.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["drip_irrigation.utils.before_request"]
# after_request = ["drip_irrigation.utils.after_request"]

# Job Events
# ----------
# before_job = ["drip_irrigation.utils.before_job"]
# after_job = ["drip_irrigation.utils.after_job"]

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
# 	"drip_irrigation.auth.validate"
# ]

# on_social_login = "drip_irrigation.auth.on_social_login"

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

