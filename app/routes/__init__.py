from .auth_routes import auth_bp
from .customer_routes import customer_bp
from .move_routes import move_bp
from .room_routes import room_bp
from .box_routes import box_bp
from .item_routes import item_bp
from .provider_routes import provider_bp

def register_blueprints(app):
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(customer_bp, url_prefix="/customer")
    app.register_blueprint(move_bp, url_prefix="/move")
    app.register_blueprint(room_bp, url_prefix="/room")
    app.register_blueprint(box_bp, url_prefix="/box")
    app.register_blueprint(item_bp, url_prefix="/item")
    app.register_blueprint(provider_bp, url_prefix="/provider")
