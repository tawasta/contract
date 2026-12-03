[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Pre-commit Status](https://github.com/tawasta/contract/actions/workflows/pre-commit.yml/badge.svg?branch=17.0)](https://github.com/tawasta/contract/actions/workflows/pre-commit.yml?query=branch%3A17.0)

Contracts
=========

This repository provides features extending Contracts.

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[contract_auditlog](contract_auditlog/) | 17.0.1.1.0 |  | Adds audit log rules for contract and contract line
[contract_default_name](contract_default_name/) | 17.0.1.0.0 |  | Default name for contracts lastname firstname
[contract_edit_all_lines_next_invoice_date](contract_edit_all_lines_next_invoice_date/) | 17.0.1.0.0 |  | Edit all contract's lines' Date of Next Invoice at once
[contract_edit_last_date_invoiced](contract_edit_last_date_invoiced/) | 17.0.1.0.0 |  | Allows editing last invoiced date (in case of refunds etc.)
[contract_invoice_address](contract_invoice_address/) | 17.0.1.0.0 |  | Add invoice address to contracts and force its commercial partner
[contract_line_helper_fields](contract_line_helper_fields/) | 17.0.1.0.1 |  | Helper fields for contract lines to help searching related information
[contract_line_list_view](contract_line_list_view/) | 17.0.1.0.0 |  | Adds list view of contract lines
[contract_line_optional_fields](contract_line_optional_fields/) | 17.0.1.0.0 |  | Set contract line fields as optional, so users can hide them
[contract_line_partner](contract_line_partner/) | 17.0.1.0.0 |  | Allows defining a partner to contract lines
[contract_line_recurring_defaults](contract_line_recurring_defaults/) | 17.0.1.0.0 |  | Allows defining global defaults for contract lines
[contract_line_recurring_next_date_synchronized](contract_line_recurring_next_date_synchronized/) | 17.0.1.0.0 |  | Add information about next contract invoicing if they are synchronized
[contract_line_stop_ignore_last_date_invoice](contract_line_stop_ignore_last_date_invoice/) | 17.0.1.0.0 |  | When stopping a contract line, the 'Last Date Invoiced' is ignored
[contract_link_another_contract](contract_link_another_contract/) | 17.0.1.0.0 |  | Shows all contracts with the same payee on the main contract
[contract_mass_create_invoices](contract_mass_create_invoices/) | 17.0.1.0.0 |  | Manually create invoices for multiple contracts
[contract_mass_edit_lines](contract_mass_edit_lines/) | 17.0.1.0.0 |  | Allows mass editing contract lines from contract tree view
[contract_optional_fields](contract_optional_fields/) | 17.0.1.0.0 |  | Set contract fields as optional in tree view
[contract_page_partner](contract_page_partner/) | 17.0.1.0.0 |  | Contract Page Partner
[contract_partner_ref](contract_partner_ref/) | 17.0.1.0.0 |  | Show partner membership number in contract views
[contract_portal_date_end](contract_portal_date_end/) | 17.0.1.0.0 |  | Toggleable showing of Date End in Contract Portal View's lines
[contract_portal_date_start](contract_portal_date_start/) | 17.0.1.0.0 |  | Toggleable showing of Date Start on Contract Portal Views
[contract_portal_hide_message_thread](contract_portal_hide_message_thread/) | 17.0.1.0.0 |  | Adds a toggle for hiding the contract messaging section
[contract_portal_invoice_address](contract_portal_invoice_address/) | 17.0.1.0.0 |  | Toggleable showing of contract's invoice address in portal
[contract_portal_product_default_code](contract_portal_product_default_code/) | 17.0.1.0.0 |  | Toggle internal reference in separate column on contract lines
[contract_product_analytic_tags](contract_product_analytic_tags/) | 17.0.1.0.0 |  | Adds contract line analytic tags from products
[contract_product_usage](contract_product_usage/) | 17.0.1.0.0 |  | Show contracts and contract lines where product is used in
[contract_remove_unlink_right](contract_remove_unlink_right/) | 17.0.1.0.0 |  | Disallow deleting contracts (always archive them)
[contract_shipping_address](contract_shipping_address/) | 17.0.1.0.1 |  | Add shipping address to contracts
[contract_template](contract_template/) | 17.0.1.0.0 |  | Contract Template
[contract_template_additional_fields](contract_template_additional_fields/) | 17.0.1.0.0 |  | Invoice interval, payment term and responsible to Contract Template
[contract_terminate_reason_default](contract_terminate_reason_default/) | 17.0.1.0.0 |  | Fetch default termination reason from settings
[contract_to_subscription](contract_to_subscription/) | 17.0.1.0.0 |  | Migrate contracts to subscriptions
[contract_use_customer_as_invoicing_contact](contract_use_customer_as_invoicing_contact/) | 17.0.1.0.0 |  | Default value to a contract's invoicing contact
[contract_use_existing_invoice](contract_use_existing_invoice/) | 17.0.1.0.0 |  | Add lines to an existing invoice instead of creating a new invoice
[fastapi_subscription_api](fastapi_subscription_api/) | 17.0.1.2.0 |  | FastApi-based endpoint for checking for an ongoing subscription
[fastapi_subscription_api_check_for_overdue_invoices](fastapi_subscription_api_check_for_overdue_invoices/) | 17.0.1.0.0 |  | Optionally deny membership in the subscription API for contacts with overdue subscription invoices
[only_one_subscription_in_cart](only_one_subscription_in_cart/) | 17.0.1.1.0 |  | Allow to have only one subscription in cart
[partner_member_certificate_report](partner_member_certificate_report/) | 17.0.1.1.0 |  | Enables printing a certificate PDF for a partner, listing their ongoing subscriptions.
[partner_member_certificate_report_check_for_overdue_invoices](partner_member_certificate_report_check_for_overdue_invoices/) | 17.0.1.0.0 |  | Optionally deny printing the membership certificate from the portal for contacts with overdue subscription invoices
[partner_overdue_subscription_invoices_field](partner_overdue_subscription_invoices_field/) | 17.0.1.0.0 |  | New computed field for easy programmatic access to partners with overdue subscription-related invoices
[partner_subscribable_products_currently_in_progress](partner_subscribable_products_currently_in_progress/) | 17.0.1.0.0 |  | New computed field for easy programmatic access to the subscribable products a partner currently has in ongoing subscriptions
[sale_subscription_employee_auto](sale_subscription_employee_auto/) | 17.0.1.0.0 |  | Luo hr.employee partnerin tiedoilla kun jäsenyys tulee voimaan.
[sale_subscription_invoice_header_title](sale_subscription_invoice_header_title/) | 17.0.1.0.0 |  | Subscription Invoice Header Title
[sale_subscription_line_split](sale_subscription_line_split/) | 17.0.1.0.0 |  | Allows splitting subscription lines based on quantity
[sale_subscription_unit_price](sale_subscription_unit_price/) | 17.0.1.0.0 |  | Add unit_price to sale.subscription and tree view
[subscription_accrual_rule](subscription_accrual_rule/) | 17.0.1.0.1 |  | Add accrual rules to subscriptions
[subscription_analytic](subscription_analytic/) | 17.0.1.0.0 |  | Add analytic distribution to subscription lines
[subscription_auditlog](subscription_auditlog/) | 17.0.1.1.0 |  | Adds audit log rules for sale subscription and subscription line
[subscription_closing](subscription_closing/) | 17.0.1.0.3 |  | Allows ending subscription to a future date
[subscription_create_invoice_without_messagepost](subscription_create_invoice_without_messagepost/) | 17.0.1.0.0 |  | Subscription Create Invoice without Message Post
[subscription_customer_contact](subscription_customer_contact/) | 17.0.1.0.0 |  | Add a Customer Contact on subscription and propagate to invoices
[subscription_customer_reference](subscription_customer_reference/) | 17.0.1.0.1 |  | Add customer reference to subscriptions
[subscription_disable_qty_in_cart](subscription_disable_qty_in_cart/) | 17.0.1.0.0 |  | Disable changing subscription product quantity in cart
[subscription_free_product](subscription_free_product/) | 17.0.1.0.0 |  | Add a free subscription when purchasing a subscription product
[subscription_import](subscription_import/) | 17.0.1.0.0 |  | Upload and Generate Subscriptions
[subscription_invite](subscription_invite/) | 17.0.1.0.0 |  | Subscription: Invite Others
[subscription_invoice_notify](subscription_invoice_notify/) | 17.0.1.0.0 |  | Subscription Invoice Notify
[subscription_invoice_queue](subscription_invoice_queue/) | 17.0.1.0.0 |  | Create invoices as queued jobs
[subscription_line_change_product_variant](subscription_line_change_product_variant/) | 17.0.1.1.0 |  | Substriction Line Change product variant and create invoice
[subscription_line_closing](subscription_line_closing/) | 17.0.1.2.0 |  | Allows ending subscription lines without deleting them
[subscription_line_cost](subscription_line_cost/) | 17.0.1.0.0 |  | Allows defining a cost to subscription lines
[subscription_line_list_view](subscription_line_list_view/) | 17.0.1.0.1 |  | Creates a tree view for subscription lines
[subscription_line_marker](subscription_line_marker/) | 17.0.1.0.0 |  | Append (#START# - #END#) to subscription line description
[subscription_line_partner](subscription_line_partner/) | 17.0.1.0.4 |  | Allows defining a partner to subscription lines
[subscription_line_partner_name_from_sale_to_invoice](subscription_line_partner_name_from_sale_to_invoice/) | 17.0.1.0.0 |  | Show the subscriber's name on invoice lines invoiced from a sale order
[subscription_line_related_sale_order_line](subscription_line_related_sale_order_line/) | 17.0.1.0.0 |  | Add SO line information for subscription lines
[subscription_modification](subscription_modification/) | 17.0.1.0.1 |  | Add modification log to subscriptions
[subscription_multicompany](subscription_multicompany/) | 17.0.1.0.0 |  | Adds missing multi-company support to subscriptions
[subscription_period_markers](subscription_period_markers/) | 17.0.1.1.0 |  | Support for #START# and #END# markers in subscription lines
[subscription_prorate](subscription_prorate/) | 17.0.1.0.0 |  | Prorate subscription price to allow synchronous subscription dates
[subscription_shipping_address](subscription_shipping_address/) | 17.0.1.0.0 |  | Add shipping address to subscriptions
[subscription_usability_improvements](subscription_usability_improvements/) | 17.0.1.0.0 |  | Add basic searches, groupings and optional fields to subscriptions
[subscription_use_existing_invoice](subscription_use_existing_invoice/) | 17.0.1.0.0 |  | Add subscription lines to an existing draft invoice
[subscription_use_existing_subscription](subscription_use_existing_subscription/) | 17.0.1.0.1 |  | Add new subscription lines to existing subscription
[subscription_user_default](subscription_user_default/) | 17.0.1.0.0 |  | Configurable Default or Core User for Sale Subscriptions
[website_sale_hide_subscribable_products](website_sale_hide_subscribable_products/) | 17.0.1.0.0 |  | Hide subscribable products from the shop
[website_subscription](website_subscription/) | 17.0.1.3.0 |  | Subscriptions in website portal
[website_subscription_customer_reference](website_subscription_customer_reference/) | 17.0.1.0.0 |  | Show and edit the customer reference of a subscription in the portal
[website_subscription_edit](website_subscription_edit/) | 17.0.1.0.0 |  | Allows editings subscriptions from user portal
[website_subscription_partner_edit](website_subscription_partner_edit/) | 17.0.1.1.1 |  | Website subscription edit partner

[//]: # (end addons)
