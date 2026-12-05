# Real Estate Advertisement

An Odoo 17 add-on for creating and managing real estate property advertisements and buyer offers.

## Features

- Manage property advertisements, including type, tags, availability, areas, and salesperson.
- Track each property's status: New, Offer Received, Sold, or Cancelled.
- Record offers with a buyer, price, validity period, and deadline.
- Accept or refuse pending offers. Accepting an offer records its price as the property's selling price and marks the property as sold.
- Prevent offers from being created for sold or cancelled properties.

## Requirements

- Odoo 17.0
- The `base` Odoo module

## Module structure

- `models/`: Python model definitions.
- `security/ir.model.access.csv`: model access rights.
- `views/`: model forms, lists, search views, actions, and menus.
- `__manifest__.py`: module metadata and ordered data-file loading.

## Installation

1. Copy or clone this directory into an Odoo add-ons directory.
2. Ensure that directory is included in Odoo's `addons_path`.
3. Restart Odoo and update the Apps list.
4. Install **The Real Estate Advertisement** from the Apps menu.

## Usage

Open **Real Estate Ads** in the Odoo app menu. Create properties under **Advertisements → Properties**. Add offers from a property's **Offers** tab or manage them under **Advertisements → Offers**. Accepting an offer marks its property as sold.

Property types and tags are managed from **Real Estate Ads → Settings**.

## License

LGPL-3
