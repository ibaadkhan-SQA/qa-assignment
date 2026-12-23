import os

# Public demo credentials, printed on the saucedemo login page.
STANDARD_USER = "standard_user"
LOCKED_OUT_USER = "locked_out_user"
PASSWORD = os.getenv("SAUCE_PASSWORD", "secret_sauce")
