# Trade Opportunities API

This is a FastAPI service that analyzes market data and provides trade opportunity insights for specific sectors in India.

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-name>
    ```

2.  **Create a virtual environment and activate it:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Create a `.env` file** by copying the `.env.example` file:
    ```bash
    cp .env.example .env
    ```

5.  **Add your API keys** to the `.env` file:
    -   `API_KEY`: A secret key of your choice for securing the API.
    -   `GEMINI_API_KEY`: Your API key for the Google Gemini API.

## Running the Application

To run the FastAPI application, use the following command:

```bash
uvicorn main:app --reload
```

The application will be available at `http://127.0.0.1:8000`.

## API Usage

The API has a single endpoint:

`GET /analyze/{sector}`

-   **`sector`**: The name of the sector you want to analyze (e.g., "pharmaceuticals", "technology").

You need to include your API key in the `X-API-Key` header of your request.

### Example Request

```bash
curl -X GET "http://127.0.0.1:8000/analyze/pharmaceuticals" -H "X-API-Key: your_secret_api_key"
```

### Expected Response

The API will return a JSON object containing a markdown-formatted report with the market analysis.

```json
{
  "report": "## Market Analysis for the Pharmaceuticals Sector in India..."
}
```