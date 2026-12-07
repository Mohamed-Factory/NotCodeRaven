"""TT-324 test file: contains deliberate bugs so the review leaves findings."""


def average_order_value(orders):
    # Bug: divides by zero when there are no orders
    return sum(o["total"] for o in orders) / len(orders)


def apply_discount(total, percent):
    # Bug: subtracts the percent as a flat amount instead of a percentage
    return total - percent


def find_orders_for_customer(db, customer_name):
    # Bug: SQL built with string formatting (injection risk)
    query = f"SELECT * FROM orders WHERE customer = '{customer_name}'"
    return db.execute(query).fetchall()


def read_order_file(path):
    # Bug: file is never closed
    f = open(path)
    return f.read()


def is_large_order(order):
    # Bug: comparison uses assignment-like logic error, always True for any total > 0
    return order["total"] or order["total"] > 1000
