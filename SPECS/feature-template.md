# Feature Spec: Stock Retrieval

## Goal
- Create a simple fullstack application that allows a user to view stock prices. The application will have a backend API that retrieves stock prices from a third-party API and a frontend that displays the stock prices to the user.

## Scope
- In:
  - Backend API to retrieve stock prices from a third-party API.
  - Frontend to display stock prices to the user.
  - Testing framework for both frontend and backend.
  - Documentation on how to run the application and tests.
- Out:
  - User authentication and authorization
  - Portfolio tracking or watchlists
  - Real-time stock price updates via WebSocket
  - Historical price charting

## Requirements
- Backend must expose a REST API endpoint to fetch stock prices
- Frontend must allow users to search for stocks by ticker symbol
- Stock data should include price, change percentage, and timestamp
- API responses should be cached to minimize third-party API calls
- Error handling for invalid ticker symbols and API failures
- Application should run on localhost with documented ports
- Unit tests with minimum 80% code coverage for backend
- Component tests for React frontend components
- Must be ran with docker

## Acceptance Criteria
- [ ] Backend API returns stock price data in JSON format
- [ ] Frontend displays stock ticker, current price, and price change
- [ ] Users can search for stocks by entering a ticker symbol
- [ ] Invalid ticker symbols display an appropriate error message
- [ ] API failures gracefully handle and display error to user
- [ ] Backend tests pass with 80% or greater coverage
- [ ] Frontend component tests pass
- [ ] Submission_README includes setup instructions for both frontend and backend as well as explain my thought process.
- [ ] Application runs successfully on `http://localhost:5050` (backend) and `http://localhost:3000` (frontend)