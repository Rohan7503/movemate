from db import call_procedure

def create_service_provider(name, service_type, contact_no, email, avg_rating):
    return call_procedure(
        "create_service_provider",
        (name, service_type, contact_no, email, avg_rating)
    )

def get_all_providers():
    return call_procedure("get_all_service_providers")

def link_provider_to_move(move_id, provider_id):
    return call_procedure("add_provider_to_move", (move_id, provider_id))

def get_providers_by_move(move_id):
    return call_procedure("get_providers_by_move", (move_id,))
