#_json_default
import os
from decimal import Decimal

import json 
import pandas as pd
from dotenv import load_dotenv
from openrouter import OpenRouter

from src.metrics import(
    average_ticket_value,
    cancellation_fee,
    completed_orders,
    monthly_revenue,
    products_sold,
    total_orders,
    total_revenue,
    unique_clients,
)

DEFAULT_MODEL = "openai/gpt-4o-mini"

def build_data_context(df: pd.DataFrame) -> dict[str, object]:
    revenue_by_month = monthly_revenue(df).to_dict(orient="records")
    return{
        "completed_orders": len(completed_orders(df)),
        "total_revenue": float(total_revenue(df)),
        "total_orders": total_orders(df),
        "products_sold": products_sold(df),
        "unique_clients": unique_clients(df),
        "average_ticket_value": float(average_ticket_value(df)),
        "cancellation_rate": cancellation_fee(df),
        "monthly_revenue": revenue_by_month,

    }


def build_prompt(question: str, data_context: dict[str, object]) -> str:
    data = json.dumps(data_context, ensure_ascii=False, default=_json_default)
    return f"""You are a sales data assistant.
    Answer in Brazilian Portuguese, clearly and without inventing data.
    Use only the calculated data below. If it is not enough to answer, say that you do not know based on the provided data
    
    Question: {question}
    Calculated data: {data}"""


def ask_openrouter(question: str, df: pd.DataFrame) -> str:
    _ = load_dotenv()
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return "Defina OPENROUTER_API_KEY para conversar com os dados."

    try:
        with OpenRouter(api_key=api_key) as client:
            response = client.chat.send(
                model=os.getenv("OPENROUTER_MODEL", DEFAULT_MODEL),
                messages=[
                    {
                        "role": "user",
                        "content": build_prompt(question, build_data_context(df)),
                    }
                ],
            )
        content = response.choices[0].message.content
        if isinstance(content, str):
            return content
        return "O modelo não retornou uma resposta válida. Tente novamente."
    except Exception as exc:
        print(exc)
        return "Não foi possível conectar ao OpenRouter. Tente novamente."


def _json_default(value: object) -> str:
    if isinstance(value, Decimal):
        return str(value)
    raise TypeError(f"Unsupported value: {type(value).__name__}")