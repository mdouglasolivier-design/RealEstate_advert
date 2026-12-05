# Real Estate Advertisement

An Odoo 17 add-on for creating and managing real estate property advertisements and buyer offers.

## Features

- Manage property advertisements, including type, tags, availability, areas, and salesperson.
- Track each property's status: New, Offer Received, Sold, or Cancelled.
- Record offers with a buyer, price, validity period, and deadline.
- Accept, refuse, and automatically expire offers. Accepting an offer records its price as the property's selling price and marks the property as sold.
- Prevent offers from being created for sold or cancelled properties.
- Publish selected properties on a public website; listings remain private unless explicitly published.
- Generate property PDF reports and create offers through a guided wizard.
- Use currency-aware prices and translatable interface strings.

## Requirements

- Odoo 17.0
- Odoo modules: `base`, `mail`, and `website`

## Module structure

- `models/`: Python model definitions.
- `controllers/`: public website routes for published properties.
- `views/`: backend forms, website templates, search views, actions, and menus.
- `security/ir.model.access.csv`: model access rights.
- `data/`: property-reference sequence, offer email template, and expiration cron.
- `wizard/`: guided offer creation.
- `report/`: printable property details report.
- `static/`: website styles.
- `demo/`: sample properties, tags, buyers, and offers.
- `tests/`: automated Odoo transaction tests.
- `i18n/`: translation template for localizing module strings.
- `__manifest__.py`: module metadata and ordered data-file loading.

## Installation

1. Copy or clone this directory into an Odoo add-ons directory.
2. Ensure that directory is included in Odoo's `addons_path`.
3. Restart Odoo and update the Apps list.
4. Install **The Real Estate Advertisement** from the Apps menu.

## Usage

Open **Real Estate Ads** in the Odoo app menu. Create properties under **Advertisements → Properties**. Add offers from a property's **Offers** tab or manage them under **Advertisements → Offers**. Accepting an offer marks its property as sold.

Property types and tags are managed from **Real Estate Ads → Settings**.
Use **New Offer** on a property to open the offer wizard. The **Print** menu contains the property report. Enable **Published on Website** to make an available property visible at `/real-estate/properties`.

## License

LGPL-3
