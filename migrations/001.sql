CREATE TABLE approved (po_line TEXT PRIMARY KEY, unit_minor INTEGER NOT NULL CHECK(unit_minor >= 0));
CREATE TABLE billed (invoice_line TEXT PRIMARY KEY, po_line TEXT NOT NULL,
                     quantity INTEGER NOT NULL CHECK(quantity > 0),
                     unit_minor INTEGER NOT NULL CHECK(unit_minor >= 0));
