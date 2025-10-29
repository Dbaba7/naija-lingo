# Naija-Lingo API

The Naija-Lingo API is a cultural-translation-as-a-service. It's a web service that any developer in the world can use to understand and integrate Nigerian slang, pidgin, and cultural context into their own apps.

## Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/naija-lingo-api.git
    ```
2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Create a `.env` file** in the root of the project and add the following environment variables:
    ```
    MONGO_URL=mongodb://localhost:27017
    DB_NAME=naija_lingo
    ```
4.  **Run the application:**
    ```bash
    python -m naija_lingo_api
    ```
    The application will be running at `http://localhost:8000`.

## API Endpoints

### Search

*   **GET /api/v1/search?term={term}**
    *   Searches for a given term in the database.
    *   **term** (string, required): The term to search for.
    *   **Returns:** A list of matching lingo entries.
    *   **Example:**
        ```bash
        curl "http://localhost:8000/api/v1/search?term=sapa"
        ```

## Running the Tests

To run the tests, use the following command:

```bash
pytest
```
