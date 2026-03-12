import json
from jsonschema import validate


def validate_json_schema(response, schema_path):
    """
    Validate API response against JSON schema.

    Parameters:
    response : API response object
    schema_path : path to schema JSON file

    This function ensures response structure matches schema.
    """

    # Convert response to JSON
    response_body = response.json()

    # Load schema file
    with open(schema_path) as schema_file:
        schema = json.load(schema_file)

    # Validate response against schema
    validate(instance=response_body, schema=schema)