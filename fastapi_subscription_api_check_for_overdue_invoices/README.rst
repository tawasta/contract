.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

============================================
Subscription API: Check for Overdue Invoices
============================================

* Glue module between ``fastapi_subscription_api`` and
  ``partner_overdue_subscription_invoices_field``.
* Adds a setting that makes the subscription status API also consider overdue
  subscription invoices. When the setting is on, a contact with an ongoing
  subscription but overdue subscription invoices is reported as a non-member
  (``"is_member": false``).
* A contact listed on a line of a subscription with overdue invoices is
  reported as a non-member, regardless of who the subscription's partner
  (payer) is. This matches how the API decides membership: by the partner of
  the subscription line.
* The setting is off by default, i.e. installing the module does not change
  the API's behaviour.

Configuration
=============
* Go to Settings > General Settings > Contacts and check
  'Subscription API: Check for Overdue Invoices'.

Usage
=====
* Call the subscription status API as before (see ``fastapi_subscription_api``).
  The response format is unchanged.

Known issues / Roadmap
======================
* The overdue information comes from the contact's
  'Has Overdue Subscription Invoices?' field. An invoice that becomes overdue
  only through the passage of time is taken into account after the nightly
  scheduled action has refreshed the field.
* Overdue invoices of any of the contact's subscriptions count, also closed
  ones and those without products marked 'API Check: Count as Having an
  Active Subscription'.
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
