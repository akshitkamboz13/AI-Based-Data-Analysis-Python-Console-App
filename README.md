# Data Analysis Python Console Based App

A powerful console-based data analysis tool that leverages Google's Gemini AI to help you analyze CSV and Excel files using natural language queries.

## Features

- **Natural Language Queries**: Ask questions about your data in plain English
- **Multi-format Support**: Works with both CSV (`.csv`) and Excel (`.xlsx`) files
- **AI-Powered Analysis**: Uses Google Gemini AI to generate pandas expressions
- **Rich Console Output**: Beautiful formatted tables and colored output
- **Query History**: Automatically saves all your queries and results
- **Safety Checks**: Built-in security measures to prevent unsafe code execution
- **Interactive Interface**: Easy-to-use console interface

## Prerequisites

- Python 3.7 or higher
- Google Gemini API key

## Installation

1. **Clone the repository** (or download the files)
   ```bash
   git clone <repository-url>
   cd "Data Analysis Python Console Based App"
   ```

2. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your Gemini API key**
   
   You need to obtain a Google Gemini API key and set it as an environment variable:
   
   **Windows (PowerShell):**
   ```powershell
   $env:GEMINI_API_KEY="your_api_key_here"
   ```
   
   **Windows (Command Prompt):**
   ```cmd
   set GEMINI_API_KEY=your_api_key_here
   ```
   
   **For permanent setup**, add the API key to your system environment variables.

## Usage

1. **Run the application**
   ```bash
   python geminidb.py
   ```

2. **Provide your data file**
   - Enter the path to your CSV or Excel file when prompted
   - Supported formats: `.csv`, `.xlsx`

3. **Ask questions about your data**
   - Type natural language questions about your dataset
   - Examples:
     - "What are the top 5 highest values in the sales column?"
     - "Show me the average age by gender"
     - "How many rows contain missing values?"
     - "What's the correlation between price and quantity?"

4. **View results**
   - Results are displayed in beautifully formatted tables
   - All queries and results are automatically saved to `query_history.txt`

5. **Exit**
   - Type `exit` or `quit` to close the application

## Example Session

```
=== Data Query with Gemini (Advanced) ===
Enter path to your file (.csv or .xlsx): data/sales.csv
Loaded data with columns: Date, Product, Sales, Region, Quantity

Sample data:
┌────────────┬─────────┬───────┬────────┬──────────┐
│ Date       │ Product │ Sales │ Region │ Quantity │
├────────────┼─────────┼───────┼────────┼──────────┤
│ 2023-01-01 │ Widget  │ 1000  │ North  │ 50       │
│ 2023-01-02 │ Gadget  │ 1500  │ South  │ 75       │
└────────────┴─────────┴───────┴────────┴──────────┘

What do you want to know about your data? Show me the top 3 products by sales

Sending your question to Gemini...

Gemini's pandas expression: df.nlargest(3, 'Sales')[['Product', 'Sales']]

====== RESULT ======
┌─────────┬───────┐
│ Product │ Sales │
├─────────┼───────┤
│ Gadget  │ 1500  │
│ Widget  │ 1000  │
│ Tool    │ 800   │
└─────────┴───────┘
====================
```

## Project Structure

```
Data Analysis Python Console Based App/
├── geminidb.py          # Main application file
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── query_history.txt   # Auto-generated query history (created after first use)
└── .gitignore         # Git ignore file
```

## Security Features

- **Code validation**: Checks generated expressions for potentially unsafe operations
- **Restricted execution**: Only allows safe pandas operations
- **No file system access**: Prevents file operations through generated code
- **Single-line expressions**: Limits complexity of generated code

## Dependencies

- **pandas**: Data manipulation and analysis
- **google-generativeai**: Google Gemini AI integration
- **rich**: Enhanced console output and formatting

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source. Feel free to use, modify, and distribute as needed.

## Troubleshooting

### Common Issues

1. **"GEMINI_API_KEY not found"**
   - Make sure you've set the environment variable correctly
   - Restart your terminal/command prompt after setting the variable

2. **"File does not exist"**
   - Check the file path is correct
   - Use absolute paths if relative paths don't work
   - Ensure the file has the correct extension (.csv or .xlsx)

3. **"Unsupported file format"**
   - Only CSV and Excel files are supported
   - Check your file extension

4. **Package installation issues**
   - Make sure you have Python 3.7+ installed
   - Try upgrading pip: `python -m pip install --upgrade pip`
   - Install packages individually if bulk install fails

## Future Enhancements

- Support for more file formats (JSON, Parquet, etc.)
- Data visualization capabilities
- Export results to various formats
- Advanced query suggestions
- Database connectivity
- Web interface option

---

**Happy Data Analysis!**