from db import call_procedure

def create_or_get_address(st_no, st_name, town, zip):
    return call_procedure(
        "create_or_get_address",
        (st_no, st_name, town, zip)
    )

def get_address(address_id):
    return call_procedure("get_address_by_id", (address_id,))
