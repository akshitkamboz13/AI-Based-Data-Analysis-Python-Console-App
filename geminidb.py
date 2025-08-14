import pandas as pd
import os
import sys
from typing import Any
import google.generativeai as genai

try:
    from rich import print
    from rich.console import Console
    from rich.table import Table
except ImportError:
    print = __builtins__.print  # fallback
    Console = None

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
HISTORY_FILE = "query_history.txt"

def gemini_query(prompt: str) -> str:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel("gemini-1.5-flash-latest")
    response = model.generate_content(prompt)
    return response.text.strip()

def select_file():
    print("[bold cyan]Enter path to your file (.csv or .xlsx):[/] ", end="")
    path = input().strip()
    if not os.path.exists(path):
        print("[red]File does not exist.[/]")
        sys.exit(1)
    return path

def load_data(path):
    if path.endswith('.xlsx'):
        df = pd.read_excel(path)
    elif path.endswith('.csv'):
        df = pd.read_csv(path)
    else:
        print("[red]Unsupported file format.[/]")
        sys.exit(1)
    
    if Console:
        console = Console()
        console.print(f"Loaded data with [bold green]{len(df)} rows[/] and [bold green]{len(df.columns)} columns[/]")
        console.print(f"Columns: [bold green]{', '.join(df.columns)}[/]")
        
        # Show data types info
        console.print("\n[bold cyan]Data Types Info:[/]")
        for col in df.columns:
            dtype = str(df[col].dtype)
            null_count = df[col].isnull().sum()
            unique_count = df[col].nunique()
            if dtype == 'object':
                sample_vals = list(df[col].dropna().unique()[:3])
                console.print(f"  [yellow]{col}[/]: {dtype} ({unique_count} unique values, {null_count} nulls) - Sample: {sample_vals}")
            else:
                console.print(f"  [yellow]{col}[/]: {dtype} ({unique_count} unique values, {null_count} nulls)")
    else:
        print(f"Loaded data with {len(df)} rows and {len(df.columns)} columns")
        print(f"Columns: {', '.join(df.columns)}")
    
    return df

def get_user_query():
    print("\n[bold yellow]What do you want to know about your data? (Type an English question):[/] ", end="")
    return input().strip()

def is_safe_expression(expr: str):
    bad_words = [
        "import", "os.", "sys.", "subprocess", "eval", "exec", "__", "open(", "write(", "remove(", "delete(", "globals", "locals", "compile", "input(", "exit(", "quit("
    ]
    # Must be single-line and no assignment or function definition
    return (
        all(word not in expr for word in bad_words)
        and "\n" not in expr
        and "def " not in expr
        and "lambda" not in expr
    )

def pretty_print_result(result: Any):
    if Console:
        console = Console()
        if isinstance(result, pd.DataFrame):
            if result.empty:
                console.print("[bold magenta]No results.[/]")
            else:
                # Create table manually for better compatibility
                table = Table(show_header=True, header_style="bold blue")
                
                # Add columns
                for col in result.columns:
                    table.add_column(str(col))
                
                # Add rows (limit to first 100 for performance)
                for _, row in result.head(100).iterrows():
                    table.add_row(*[str(item) for item in row])
                
                console.print(table)
                
                # Show count if more than 100 rows
                if len(result) > 100:
                    console.print(f"[dim]... and {len(result) - 100} more rows[/]")
                    
        elif isinstance(result, pd.Series):
            # Display as a table for better clarity
            table = Table(show_header=True, header_style="bold blue")
            table.add_column("Index")
            table.add_column("Value")
            for idx, val in result.items():
                table.add_row(str(idx), str(val))
            console.print(table)
        else:
            console.print(f"[bold green]{result}[/]")
    else:
        if isinstance(result, (pd.DataFrame, pd.Series)):
            print(result.to_string(index=False))
        else:
            print(result)

def save_history(question, expr, result):
    with open(HISTORY_FILE, "a") as f:
        f.write(f"Q: {question}\nEXPR: {expr}\nRESULT:\n{str(result)}\n{'-'*60}\n")

def main():
    if Console:
        console = Console()
        console.print("[bold blue]=== Data Query with Gemini (Advanced) ===[/]")
    else:
        print("=== Data Query with Gemini (Advanced) ===")

    path = select_file()
    df = load_data(path)
    if Console:
        console.print("[bold green]Sample data:[/]")
        table = Table(show_header=True, header_style="bold magenta")

        # Add columns
        for col in df.columns:
            table.add_column(col)

        # Add rows for first 5 records
        for _, row in df.head(5).iterrows():
            table.add_row(*[str(item) for item in row])

        console.print(table)

    else:
        print("Sample data:\n", df.head(5))

    while True:
        user_question = get_user_query()
        if user_question.lower() in ["exit", "quit"]:
            print("[bold cyan]Goodbye![/]")
            break

        # Prepare prompt with highlighted columns, data types & a tiny data sample
        columns_info = []
        for col in df.columns:
            dtype = str(df[col].dtype)
            unique_vals = df[col].nunique()
            if dtype == 'object' and unique_vals <= 10:
                sample_vals = list(df[col].dropna().unique()[:5])
                columns_info.append(f'`{col}` (type: {dtype}, sample values: {sample_vals})')
            else:
                columns_info.append(f'`{col}` (type: {dtype})')
        
        columns_str = ', '.join(columns_info)
        try:
            sample_str = df.head(2).to_markdown(index=False)
        except Exception:
            sample_str = df.head(2).to_string(index=False)

        gemini_prompt = (
            "You are a pandas data analysis assistant.\n"
            f"Here are the DataFrame columns with their data types: {columns_str}\n"
            f"Here is a sample of the data:\n{sample_str}\n"
            "IMPORTANT: For object/string columns, use string comparisons and filtering. "
            "For numeric operations like nlargest(), ensure the column is numeric. "
            "If sorting text columns, use sort_values() instead of nlargest().\n"
            "Write a single Python pandas expression (no assignment, one line, no explanation, no imports) "
            "to answer the following user query. Only return the expression.\n"
            f"User: {user_question}\n"
        )
        print("\n[bold cyan]Sending your question to Gemini...[/]\n")
        expr = gemini_query(gemini_prompt).strip().splitlines()[0]
        print(f"[bold magenta]Gemini's pandas expression:[/] [italic]{expr}[/]")

        if not is_safe_expression(expr):
            print("[red]Gemini returned code that looks unsafe or too complex. Please rephrase your question or try again.[/]")
            continue

        try:
            result = eval(expr, {"df": df, "pd": pd})
            print("\n[bold green]====== RESULT ======[/]")
            pretty_print_result(result)
            print("[bold green]====================[/]\n")
            save_history(user_question, expr, result)
        except Exception as e:
            print(f"[red]Error evaluating Gemini's code:[/] [italic]{e}[/]")
            print(f"[yellow]Gemini's code was:[/]\n{expr}")
            
            # Provide helpful suggestions based on the error
            error_str = str(e).lower()
            if "cannot use method 'nlargest'" in error_str and "dtype object" in error_str:
                print("\n[blue]💡 Suggestion:[/] The column appears to contain text/string values.")
                print("[blue]Try rephrasing your question to use sorting instead of 'top' or 'largest'.[/]")
                print("[blue]For example: 'Sort entertainment videos by potential views' or 'Show entertainment videos ordered by views'[/]")
            elif "keyerror" in error_str:
                print(f"\n[blue]💡 Suggestion:[/] Column name not found. Available columns are:")
                print(f"[blue]{', '.join(df.columns)}[/]")
            elif "boolean series key will be reindexed" in error_str:
                print("\n[blue]💡 Suggestion:[/] There might be a filtering issue. Check column names and values.")

        print("\n[dim]Type another question or 'exit' to quit.[/]")

if __name__ == "__main__":
    main()