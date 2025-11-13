import json
from sqlalchemy.types import TypeDecorator, TEXT


class JSONText(TypeDecorator):
    impl = TEXT

    def process_bind_param(self, value, dialect):
        if value in (None, "", {}):
            return None
        return json.dumps(value)

    def process_result_value(self, value, dialect):
        if not value:
            return None  # handles None and ""
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return None
