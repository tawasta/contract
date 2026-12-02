.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

===================================================
Subscription line partner name from sale to invoice
===================================================

* When a subscribable product is invoiced directly from a sale order, the
  subscriber's name is added to the invoice line description, e.g.
  "Membership, John Doe". 
* This matches how the invoices created from a subscription by 
  ``subscription_line_partner`` show the person's name  on the invoice
  lines
* Intended for situations where a person joins e.g. mid-year, and they get invoiced 
  for the remainder of the current year now, directly from the SO, 
  instead of from the subscription, and you still want the person name to show
  on the invoicelines.
* Supports also the use case if the subscribable product is configured 
  to be a "Commercial Subscription"

Configuration
=============
* None needed

Usage
=====
* Confirm a sale order with a subscribable product and create the invoice.

Known issues / Roadmap
======================
\-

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
