"""Test data kept separate from test logic (like a TestCase Design sheet in Tosca).

These are Sauce Demo's public demo accounts, shown on its login page. Not real secrets.
"""

PASSWORD = "secret_sauce"

STANDARD_USER = "standard_user"
LOCKED_OUT_USER = "locked_out_user"

# (username, password, expected error message) for the data-driven negative login test
INVALID_LOGINS = [
    ("", PASSWORD, "Epic sadface: Username is required"),
    (STANDARD_USER, "", "Epic sadface: Password is required"),
    (STANDARD_USER, "wrong_password",
     "Epic sadface: Username and password do not match any user in this service"),
    ("unknown_user", PASSWORD,
     "Epic sadface: Username and password do not match any user in this service"),
    (LOCKED_OUT_USER, PASSWORD, "Epic sadface: Sorry, this user has been locked out."),
]

CUSTOMER = {"first_name": "Apoorva", "last_name": "Tester", "postal_code": "560001"}
