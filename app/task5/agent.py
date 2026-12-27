
import os
import json
import logging
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from app.task5.tools import (
    calculate_downtime,
    estimate_repair_cost,
    generate_summary
)

from app.task5.schemas import (
    DowntimeSchema,
    RepairCostSchema,
    SummarySchema
)


# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found in .env file."
    )


# --------------------------------------------------
# 2. LOGGING CONFIGURATION
# --------------------------------------------------

LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "tool_calling.log"

logger = logging.getLogger("task5")

logger.setLevel(logging.INFO)

if not logger.handlers:

    file_handler = logging.FileHandler(
        LOG_FILE,
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)


# --------------------------------------------------
# 3. GEMINI CLIENT
# --------------------------------------------------

client = genai.Client(api_key=API_KEY)


# --------------------------------------------------
# 4. TOOL SCHEMAS
# --------------------------------------------------

tool_declarations = [

    types.FunctionDeclaration(
        name="calculate_downtime",

        description=(
            "Calculate the total downtime cost "
            "using downtime hours and cost per hour."
        ),

        parameters_json_schema={
            "type": "object",

            "properties": {
                "hours": {
                    "type": "number",
                    "description": "Downtime hours."
                },

                "cost_per_hour": {
                    "type": "number",
                    "description": "Cost for each downtime hour."
                }
            },

            "required": [
                "hours",
                "cost_per_hour"
            ]
        }
    ),

    types.FunctionDeclaration(
        name="estimate_repair_cost",

        description=(
            "Calculate total repair cost by adding "
            "parts cost and labor cost."
        ),

        parameters_json_schema={
            "type": "object",

            "properties": {
                "parts_cost": {
                    "type": "number",
                    "description": "Cost of replacement parts."
                },

                "labor_cost": {
                    "type": "number",
                    "description": "Technician labor cost."
                }
            },

            "required": [
                "parts_cost",
                "labor_cost"
            ]
        }
    ),

    types.FunctionDeclaration(
        name="generate_summary",

        description=(
            "Generate a short summary from a "
            "maintenance report."
        ),

        parameters_json_schema={
            "type": "object",

            "properties": {
                "report_text": {
                    "type": "string",
                    "description": "Full maintenance report."
                }
            },

            "required": [
                "report_text"
            ]
        }
    )
]


gemini_tool = types.Tool(
    function_declarations=tool_declarations
)


# --------------------------------------------------
# 5. TOOL AND SCHEMA MAPPING
# --------------------------------------------------

TOOL_MAP = {

    "calculate_downtime": (
        calculate_downtime,
        DowntimeSchema
    ),

    "estimate_repair_cost": (
        estimate_repair_cost,
        RepairCostSchema
    ),

    "generate_summary": (
        generate_summary,
        SummarySchema
    )
}


# --------------------------------------------------
# 6. VALIDATE TOOL ARGUMENTS
# --------------------------------------------------

def validate_arguments(tool_name, arguments):

    if tool_name not in TOOL_MAP:
        raise ValueError("Unknown tool requested.")

    if not isinstance(arguments, dict):
        raise ValueError("Tool arguments must be an object.")

    function, schema = TOOL_MAP[tool_name]

    arguments = dict(arguments)

    # JSON numbers can arrive as integers or floats.
    # Convert numeric fields to float after checking
    # their types. Reject booleans and numeric strings.

    numeric_fields = {
        "calculate_downtime": [
            "hours",
            "cost_per_hour"
        ],

        "estimate_repair_cost": [
            "parts_cost",
            "labor_cost"
        ]
    }

    for field in numeric_fields.get(tool_name, []):

        value = arguments.get(field)

        if isinstance(value, bool) or not isinstance(
            value, (int, float)
        ):
            raise ValueError(
                f"{field} must be a number."
            )

        arguments[field] = float(value)

    validated_data = schema.model_validate(arguments)

    return function, validated_data.model_dump()


# --------------------------------------------------
# 7. EXECUTE SELECTED TOOL
# --------------------------------------------------

def execute_tool(tool_name, arguments):

    function, validated_arguments = validate_arguments(
        tool_name,
        arguments
    )

    logger.info("Model decision: %s", tool_name)

    logger.info(
        "Tool arguments: %s",
        json.dumps(validated_arguments)
    )

    result = function(**validated_arguments)

    logger.info(
        "Tool execution result: %s",
        json.dumps(result)
    )

    return result


# --------------------------------------------------
# 8. MAIN GEMINI AGENT
# --------------------------------------------------

def run_agent(user_request):

    if not isinstance(user_request, str) or not user_request.strip():
        raise ValueError("Please enter a valid request.")

    if len(user_request) > 5000:
        raise ValueError("Request cannot exceed 5000 characters.")

    logger.info("New user request: %s", user_request)

    system_instruction = """
    You are an intelligent maintenance assistant.

    You have access to three tools:

    1. calculate_downtime
    2. estimate_repair_cost
    3. generate_summary

    Understand the user's request carefully.

    Select the appropriate tool when the request
    requires one of these operations.

    Never invent missing numerical values.

    If required information is missing, ask the
    user for clarification instead of guessing.

    Do not claim a tool was executed unless a
    function call was actually returned and executed.
    """

    config = types.GenerateContentConfig(
        system_instruction=system_instruction,
        tools=[gemini_tool],
        temperature=0
    )

    # Send request to Gemini

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=user_request,
        config=config
    )

    function_calls = response.function_calls

    # No function call: return normal model response.

    if not function_calls:

        final_text = response.text or "No response generated."

        output = {
            "status": "no_tool_called",
            "model_decision": "No function call",
            "tool_arguments": None,
            "tool_results": [],
            "final_response": final_text
        }

        logger.info(
            "Final response: %s",
            json.dumps(output)
        )

        return output

    # Store Gemini's function-call response.

    model_content = response.candidates[0].content

    function_response_parts = []

    tool_results = []

    # Execute each requested function after validation.

    for call in function_calls:

        tool_name = call.name

        arguments = dict(call.args or {})

        logger.info(
            "Model requested tool: %s",
            tool_name
        )

        logger.info(
            "Received arguments: %s",
            json.dumps(arguments)
        )

        result = execute_tool(
            tool_name,
            arguments
        )

        tool_results.append({
            "tool": tool_name,
            "arguments": arguments,
            "result": result
        })

        function_response_parts.append(
            types.Part.from_function_response(
                name=tool_name,
                response={
                    "result": result
                }
            )
        )

    # Send tool results back to Gemini.

    follow_up_contents = [

        types.Content(
            role="user",
            parts=[
                types.Part.from_text(
                    text=user_request
                )
            ]
        ),

        model_content,

        types.Content(
            role="user",
            parts=function_response_parts
        )
    ]

    final_model_response = client.models.generate_content(
        model=MODEL_NAME,
        contents=follow_up_contents,
        config=types.GenerateContentConfig(
            temperature=0
        )
    )

    final_text = (
        final_model_response.text
        or "Tools executed successfully."
    )

    # Return structured final output.

    output = {
        "status": "success",
        "model_decision": [
            call.name for call in function_calls
        ],
        "tool_arguments": [
            dict(call.args or {}) for call in function_calls
        ],
        "tool_results": tool_results,
        "final_response": final_text
    }

    logger.info(
        "Final response: %s",
        json.dumps(output)
    )

    return output


# --------------------------------------------------
# 9. PROGRAM ENTRY POINT
# --------------------------------------------------

def main():

    print("\n===== OPSFLO TASK 5 =====")

    print("Intelligent Maintenance Tool Calling Agent")

    print("\nAvailable tools:")

    print("1. Calculate downtime")
    print("2. Estimate repair cost")
    print("3. Generate maintenance summary")

    user_request = input(
        "\nEnter your maintenance request: "
    ).strip()

    try:

        result = run_agent(user_request)

        print("\n===== FINAL STRUCTURED OUTPUT =====")

        print(
            json.dumps(
                result,
                indent=4
            )
        )

    except Exception as error:

        logger.exception(
            "Task 5 execution failed."
        )

        print("\nError:", error)


if __name__ == "__main__":
    main()
