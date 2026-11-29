.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

==============================================
Member Certificate: Check for Overdue Invoices
==============================================

* Glue module between ``partner_member_certificate_report`` and
  ``partner_overdue_subscription_invoices_field``.
* Adds a setting that denies printing the membership certificate from the
  portal for contacts with overdue subscription invoices. The print link is
  hidden from the portal sidebar and the print URL is refused.
* A contact listed on a line of a subscription with overdue invoices is
  denied, regardless of who the subscription's partner (payer) is.
* The setting is off by default, i.e. installing the module does not change
  the certificate's behaviour.

Configuration
=============
* Go to Settings > General Settings > Contacts and check
  'Member Certificate: Check for Overdue Invoices'.

Usage
=====
* Members print their certificate from the portal as before.

Known issues / Roadmap
======================
* Only portal printing is checked. Internal users can still print the
  certificate from the contact form.
* The overdue information comes from the contact's
  'Has Overdue Subscription Invoices?' field. An invoice that becomes overdue
  only through the passage of time is taken into account after the nightly
  scheduled action has refreshed the field.
* Overdue invoices of any of the contact's subscriptions count, also closed
  ones.
* Invoices created with the 'Sale order & Invoice' invoicing mode are not
  linked to the subscription, so they are not taken into account.

Credits
=======

Contributors
------------

* Timo Talvitie <timo.talvitie@futural.fi>

Maintainer
----------

.. image:: https://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: https://futural.fi/

This module is maintained by Futural Oy
