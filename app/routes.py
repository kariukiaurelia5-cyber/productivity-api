def register_routes(app):
    from .controllers import (
        signup, login,
        create_note, get_notes,
        update_note, delete_note
    )

    # AUTH
    app.add_url_rule('/signup', view_func=signup, methods=['POST'])
    app.add_url_rule('/login', view_func=login, methods=['POST'])

    # NOTES
    app.add_url_rule('/notes', view_func=create_note, methods=['POST'])
    app.add_url_rule('/notes', view_func=get_notes, methods=['GET'])
    app.add_url_rule('/notes/<int:id>', view_func=update_note, methods=['PATCH'])
    app.add_url_rule('/notes/<int:id>', view_func=delete_note, methods=['DELETE'])