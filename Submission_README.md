# Candidate Assessment: Spec-Driven Development With Codegen Tools

## Approach
- I wanted to create a simple application that allowed a user to create an account, login, and view a dashboard that allows them to look at stock prices.
- I choose to use Claude 4.6 Opus for code generation, as it has a good understanding of both frontend and backend development.
- I started by defining the specifications for the application, including the user stories and the API endpoints.
- I then used Claude to generate the initial code for both the frontend and backend, and iteratively refined the code based on testing and feedback.
- I also created a test suite to validate the functionality of the application, including unit tests for the backend and integration tests for the frontend.

## How To Run the Application
1. Clone the repository to your local machine.
2. Navigate to the project directory and install the dependencies for both the frontend and backend.
   - For the frontend, run `npm install` in the `frontend` directory.
   - For the backend, run `pip install -r requirements.txt` in the `backend` directory.
3. You can run the full application by running docker-compose up from the root directory, which will start both the frontend and backend services.
4. Alternatively, you can run the frontend and backend separately:
    - To run the backend, navigate to the `backend` directory and run `python run.py`. This will start the backend server on `http://localhost:5050`.
    - To Run the frontend, navigate to the `frontend` directory and run `npm start`. This will start the frontend development server on `http://localhost:3000`.
5. Once both servers are running, you can access the application by navigating to `http://localhost:3000` in your web browser.
6. You can create an account, login, and view the dashboard to see stock prices. The application is designed to be simple and easy to use, with a focus on demonstrating the capabilities of code generation tools in a spec-driven development process.
    - If you have any issues pulling a stock price, make sure you disable any ad blockers or browser extensions that might interfere with API calls. For example PI Hole interferes with the stock price API calls, so you may need to disable it temporarily to see the stock prices in the dashboard.
7. To run the tests, navigate to the `backend` directory and run `python -m pytest tests/ -v`. This will execute the test suite and provide feedback on the functionality of the backend API endpoints. You can also run it with coverage using `python -m pytest tests/ -v --cov=app --cov-report=term-missing`. You can test the frontend by navigating to the `frontend` directory and running `npm test -- --watchAll=false` or `npm test -- --watchAll=false --coverage` for coverage.