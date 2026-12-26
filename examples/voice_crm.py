"""Voice agent handoff lab. Run with Python 3.10+ and no API keys.
Local SQLite simulates a CRM. Inputs are synthetic, trusted adapter outputs.
No telephony, external writes or personal data. See README for scope.

MIT License
Copyright (c) 2026 Umair Inam
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
import sqlite3
import unittest

ROUTES = {
    "clinic": ("appointment", "front desk"),
    "restaurant": ("order", "shift lead"),
    "real-estate": ("viewing", "listing agent"),
}


def setup(db):
    db.executescript("""
    CREATE TABLE IF NOT EXISTS inbox(
      tenant TEXT, delivery TEXT, request TEXT, state TEXT, receipt TEXT,
      PRIMARY KEY(tenant, delivery));
    CREATE TABLE IF NOT EXISTS crm(
      tenant TEXT, request TEXT, state TEXT, owner TEXT, receipt TEXT,
      PRIMARY KEY(tenant, request));
    """)


def ingest(db, tenant, delivery, request, state, receipt=None):
    """Apply a verified call outcome. Unknown outcomes require human review."""
    if tenant not in ROUTES or state not in ("review", "confirmed"):
        raise ValueError("Unsupported tenant or state")
    if not all(isinstance(x, str) and x.strip() for x in (delivery, request)):
        raise ValueError("Missing identifier")
    if state == "confirmed":
        if not isinstance(receipt, str) or not receipt.strip():
            raise ValueError("Confirmation requires an upstream receipt")
    elif receipt is not None:
        raise ValueError("Unexpected receipt for review")
    with db:
        row = db.execute("INSERT OR IGNORE INTO inbox VALUES (?,?,?,?,?)",
                         (tenant, delivery, request, state, receipt))
        if row.rowcount == 0:
            prev = db.execute("SELECT request,state,receipt FROM inbox "
                              "WHERE tenant=? AND delivery=?", (tenant, delivery)).fetchone()
            if prev != (request, state, receipt):
                raise ValueError("Delivery ID reused for a different payload")
            return "duplicate"
        old = db.execute("SELECT state,receipt FROM crm WHERE tenant=? AND request=?",
                         (tenant, request)).fetchone()
        if old and old[0] == "confirmed":
            if receipt and old[1] != receipt:
                raise ValueError("Conflicting receipts require reconciliation")
            return "unchanged"
        owner = ROUTES[tenant][1] if state == "review" else "complete"
        db.execute("""INSERT INTO crm VALUES (?,?,?,?,?)
          ON CONFLICT(tenant,request) DO UPDATE SET
          state=excluded.state, owner=excluded.owner, receipt=excluded.receipt""",
                   (tenant, request, state, owner, receipt))
        return state


class Checks(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        setup(self.db)
        self.addCleanup(self.db.close)

    def test_three_industries(self):
        for tenant, (_, owner) in ROUTES.items():
            ingest(self.db, tenant, "d1", "r1", "review")
            self.assertEqual(self.db.execute("SELECT owner FROM crm WHERE tenant=?",
                                             (tenant,)).fetchone(), (owner,))
        self.assertEqual(self.db.execute("SELECT count(*) FROM crm").fetchone(), (3,))

    def test_duplicate_and_late_delivery(self):
        for delivery, state, receipt, expected in [
            ("a", "review", None, "review"),
            ("b", "confirmed", "ok1", "confirmed"),
            ("b", "confirmed", "ok1", "duplicate"),
            ("c", "confirmed", "ok1", "unchanged"),
            ("d", "review", None, "unchanged")]:
            self.assertEqual(ingest(self.db, "clinic", delivery, "request1",
                                    state, receipt), expected)
        self.assertEqual(self.db.execute("SELECT state,receipt FROM crm").fetchall(),
                         [("confirmed", "ok1")])

    def test_conflicts_roll_back(self):
        ingest(self.db, "restaurant", "a", "order1", "confirmed", "kitchen1")
        for delivery in ("a", "b"):
            with self.assertRaises(ValueError):
                ingest(self.db, "restaurant", delivery, "order1", "confirmed", "kitchen2")
        self.assertEqual(self.db.execute("SELECT count(*) FROM inbox").fetchone(), (1,))

    def test_no_false_success(self):
        with self.assertRaises(ValueError):
            ingest(self.db, "real-estate", "d", "viewing", "confirmed")
        self.assertEqual(self.db.execute("SELECT count(*) FROM crm").fetchone(), (0,))


if __name__ == "__main__":
    unittest.main(verbosity=2)
