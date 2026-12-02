# Hotel Management for Odoo

**A custom Odoo module that runs a hotel's daily operations, from reservation to invoice, in one system.**

Built from the Business Requirements Document (BRD) of **Greenview Hotel**, a mid-sized property with accommodation, dining and leisure services. The hotel was running on spreadsheets, physical files and phone calls. This module replaces that with a connected workflow on top of Odoo Accounting, so the front desk, the restaurant and the finance team all work from the same data.

| | |
|---|---|
| **Module** | `hotel_management` (Odoo application) |
| **Target platform** | Odoo 20 |
| **Built on** | Odoo Accounting, Mail/Chatter, Automation |
| **Author** | Ajnas P V |
| **License** | LGPL-3 |

---

## The business problem

The BRD lists these pain points. The table shows how the module addresses each one.

| Pain point at the hotel | How the module solves it |
|---|---|
| No central view of room availability | Every room has a live status. It becomes unavailable at check-in and available again at check-out or cancellation. Only available rooms can be assigned to a booking. |
| Guest records and ID proofs kept in physical files | Guests are Odoo contacts. The ID proof is attached to the booking, and check-in is blocked without it. |
| Food orders taken verbally or by phone, with no traceability | Orders are recorded against a checked-in booking with a unique reference, items, quantities and prices. |
| Invoicing and payment reconciliation done by hand | Room rent and food charges are collected on the booking and turned into an Odoo customer invoice at check-out. A "Paid" ribbon shows when the stay is settled. |
| No consolidated reporting | A report wizard exports bookings by date, guest and status as PDF or Excel. |

---

## How a stay flows through the system

```
 Draft              Check-In               During the stay            Check-Out
 ─────              ────────               ───────────────            ─────────
 Pick guest,   →    ID proof attached  →   Room rent recalculated  →  Nights counted,
 room, bed type,    and guest count        daily                      invoice created in
 facilities,        verified               Food orders confirmed      Odoo Accounting
 expected days      Room locked            and added to the bill      Room released
                                           Reminder on checkout day
```

1. **Draft:** The receptionist creates a booking with an auto-generated reference (`HM/BOOK/0001`). The room list is filtered to available rooms matching the chosen bed type and facilities.
2. **Check-In:** The system checks that an ID proof is attached and that details exist for every additional guest. It then locks the check-in time, marks the room unavailable and starts the room-rent charge.
3. **During the stay:** Rent is recalculated daily. Food orders (`HM/FOOD/0001`) can only be raised for checked-in bookings, and confirmed orders are added to the bill.
4. **Check-Out:** The system counts the nights (minimum one), generates the invoice with all room and food charges, and opens it for payment.
5. **Cancelled:** Cancelling frees the room and removes pending charges.

---

## Who uses it and what they get

| Role | Access |
|---|---|
| **Manager** | Full access to all hotel operations and configuration: rooms, facilities, menu, reports. Can reset a booking to draft. |
| **Receptionist** | Creates and edits bookings, guests and food orders; raises invoices. Cannot delete records. Read-only access to most configuration. |

Access rules are company-aware, so hotel data stays scoped to the right company. Booking changes (check-in, check-out, cancellation, invoicing) are tracked in the Odoo chatter for auditability.

---

## Automation

| Scheduled or automated action | Business benefit |
|---|---|
| **Daily Room Rent Update** | Bills always reflect the nights actually stayed |
| **Daily Checkout Reminder** | Guests whose expected checkout is today get an email, which reduces late checkouts |
| **Cancelled bookings archive** | Cancelled bookings are archived two days after cancellation |
| **Food menu sync** | A new food item automatically creates a matching Odoo product, so there is no duplicate entry |

---

## Requirements coverage

BRD areas delivered by this module:

| BRD area | Status |
|---|---|
| Room master data (number, bed type, rent, facilities, availability) | ✅ Implemented |
| Facilities master data | ✅ Implemented |
| Food menu: categories, items with image, price, quantity, description | ✅ Implemented |
| Sample rooms, facilities and food categories on install | ✅ Implemented |
| Booking record with reference, additional guests, ID proof, expected days and date | ✅ Implemented |
| Workflow: Draft, Check-In, Check-Out, Cancelled, with check-in validations | ✅ Implemented |
| List view: overdue and due-today highlighting, search, filters, grouping, newest first, cancelled hidden by default | ✅ Implemented |
| Food orders for checked-in bookings, with automatic guest and date | ✅ Implemented |
| Payment lines (rent and food) and invoice at check-out, "Paid" indicator | ✅ Implemented |
| Guest list under Reception, guests flagged as hotel guests | ✅ Implemented |
| Automated reminder, archive and menu sync | ✅ Implemented |
| Manager and Receptionist roles | ✅ Implemented |
| Hotel management report with date, guest and status filters, in PDF and Excel | ✅ Implemented |

---

## Quick start

### Requirements
- Odoo 20 with these apps: Accounting (`account`), Discuss/Mail (`mail`), Automation (`base_automation`)
- Python package `xlsxwriter` for Excel reports (normally bundled with Odoo)

### Install
```bash
git clone https://github.com/ajnaspv/odoo_hotel_management.git
```
1. Add the cloned folder to `addons_path` in your Odoo configuration.
2. Restart the Odoo server.
3. Turn on developer mode, then go to **Apps → Update Apps List**.
4. Search for **Hotel management** and click **Install**.

To update after pulling changes:
```bash
./odoo-bin -c /path/to/odoo.conf -u hotel_management -d your_database
```

### First-time setup
1. Create or select the hotel company and set its name, address, logo and currency.
2. Assign users to the **Receptionist** or **Manager** group under *Hotel Management*.
3. Review rooms, rates, facilities and menu items in **Hotel Management → Configuration**.
4. Set up accounting so invoices can be created at check-out.
5. Set up an outgoing mail server to deliver checkout reminders.

---

## Menu overview

```
Hotel Management
├── Reception
│   ├── Accommodation       (bookings, check-in/out)
│   ├── Order Food          (room service orders)
│   └── Hotel Guests
├── Hotel Management Report (PDF / Excel)
└── Configuration
    ├── Rooms
    ├── Hotel Facilities
    ├── Room Facilities
    ├── Food Items
    └── Food Category
```

---

## For developers

<details>
<summary>Module structure</summary>

```
hotel_management/
├── __manifest__.py
├── controllers/     # Excel report download endpoint
├── data/            # Sequences, cron jobs, mail template, automated action, demo data
├── models/          # Rooms, accommodation, guests, food, payments
├── reports/         # PDF report template
├── security/        # Groups and access rules
├── static/src/js/   # Excel report action handler
├── views/           # Forms, lists and menus
└── wizard/          # Report wizard and food quantity wizard
```
</details>

---

## Contributing

Suggestions and pull requests are welcome. For larger changes, please open an issue first to discuss what you would like to change.

## License

Licensed under the [GNU LGPL v3](https://www.gnu.org/licenses/lgpl-3.0.html).

## Author

**Ajnas P V**: [github.com/ajnaspv](https://github.com/ajnaspv)
