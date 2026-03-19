# Setup & Run Instructions

## Prerequisites

- Node.js 16+ (download from https://nodejs.org/)
- npm (comes with Node.js)

## Installation

1. **Install dependencies:**
   ```bash
   npm install
   ```

## Running the Application

### Development Mode

Start the development server with hot-reload:

```bash
npm run dev
```

The app will automatically open at `http://localhost:5173`

### Production Build

Build the application for production:

```bash
npm run build
```

Outputs to `dist/` folder. Preview with:

```bash
npm run preview
```

## Testing

The application includes an integrated testing framework:

1. **Run tests in the UI:**
   - Click the 🧪 Test button in the header
   - Tests execute automatically and show results

2. **Test Coverage:**
   - 6 Search API tests
   - 5 Product Detail tests
   - 5 Cart operation tests
   - 2 Validation tests
   - **Total: 18 tests** validating all core functionality

## Features

### Product Search

- Search by brand name (e.g., "Patagonia")
- Search by product name (e.g., "Jacket")
- Search by tags (e.g., "luxury", "waterproof")
- Filter by category (Outerwear, Footwear, Bottoms, etc.)
- Real-time results with loading states

### Product Detail View

- Full product information with large image
- Star ratings with review count
- Price display
- Description and detailed specs

### Add to Cart

- Select from available colors
- Select from available sizes
- Adjust quantity (1 to available stock)
- Validation ensures all options selected
- Success/error messaging
- Cart badge updates in real-time

### Testing Framework

- 18 comprehensive tests
- Tests grouped by category
- Timing information for each test
- Pass/fail statistics with percentage
- Color-coded results (green for pass, red for fail)
- Re-runnable without page refresh

## Project Structure

```
spec-driven-development/
├── src/
│   ├── App.jsx              # Main React component with all features
│   └── main.jsx             # React entry point
├── index.html               # HTML entry point
├── package.json             # Dependencies
├── vite.config.js          # Vite configuration
├── Shirisha_eCommerce_SPECS/
│   ├── ecommerce-core.md   # Core features spec
│   └── testing-framework.md # Testing framework spec
├── RULES.md                # Spec-first development rules
├── README.md               # Assessment requirements
└── TODO.md                 # Task tracking
```

## Development Notes

### Spec-First Workflow

This project follows a spec-first development pattern:

- Features are documented in `Shirisha_eCommerce_SPECS/` before implementation
- All code changes match acceptance criteria in specs
- Tests validate spec requirements

### Code Generation

The application was built using Claude Copilot for:

- Component architecture and design
- API layer and data modeling
- Testing framework implementation
- UI/UX styling and responsive design
- This accelerated development while maintaining quality

### Technology Stack

- **React 18** - UI framework
- **Vite** - Build tool and dev server
- **Vanilla JavaScript** - No additional dependencies for logic
- **CSS-in-JS** - Styles embedded for simplicity

## Troubleshooting

### Port already in use

If port 5173 is in use, Vite will try the next available port. Check the terminal output.

### Dependencies not installing

```bash
rm -r node_modules package-lock.json
npm install
```

### Tests not running

Make sure you're viewing the app in a browser (not terminal). Click the 🧪 Test button.

## API Documentation

The app includes a complete API layer with simulated network delays:

### `api.searchProducts(query, category)`

- Returns filtered products
- Query: text search across brand/name/tags
- Category: "All" or specific category name

### `api.getProduct(id)`

- Fetches single product by ID
- Returns full product details

### `api.addToCart(productId, qty, color, size)`

- Adds item to cart with validation
- Validates stock, color, size, quantity
- Returns cart item with calculated total

### `api.validateProduct(product)`

- Validates product object structure
- Checks all required fields and types
