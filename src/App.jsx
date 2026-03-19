import React from 'react';

// ─── Fake Product API ────────────────────────────────────────────────────────
const PRODUCTS_DB = [
  {
    id: 1,
    name: "Arc'teryx Beta Jacket",
    brand: "Arc'teryx",
    category: "Outerwear",
    price: 599,
    rating: 4.8,
    reviews: 312,
    stock: 8,
    image: "🧥",
    description:
      "Technical hardshell for alpine pursuits. Gore-Tex Pro membrane, helmet-compatible hood, and WaterTight zippers.",
    colors: ["Black", "Ink Black", "Orca"],
    sizes: ["XS", "S", "M", "L", "XL"],
    tags: ["waterproof", "alpine", "technical"],
  },
  {
    id: 2,
    name: "Salomon XT-6 Advanced",
    brand: "Salomon",
    category: "Footwear",
    price: 180,
    rating: 4.6,
    reviews: 891,
    stock: 14,
    image: "👟",
    description:
      "Trail-inspired sneaker built for urban exploration. Aggressive grip, breathable mesh upper, and Contagrip® outsole.",
    colors: ["Lunar Rock", "Black", "Vanilla Ice"],
    sizes: ["7", "8", "9", "10", "11", "12"],
    tags: ["trail", "sneaker", "running"],
  },
  {
    id: 3,
    name: "Maison Mihara Yasuhiro Wayne",
    brand: "MMY",
    category: "Footwear",
    price: 520,
    rating: 4.5,
    reviews: 203,
    stock: 4,
    image: "👞",
    description:
      "Avant-garde platform sole with distressed leather upper. Deconstructed craftsmanship meets Japanese street culture.",
    colors: ["White", "Black/White"],
    sizes: ["39", "40", "41", "42", "43", "44"],
    tags: ["designer", "platform", "luxury"],
  },
  {
    id: 4,
    name: "Patagonia Nano Puff Hoody",
    brand: "Patagonia",
    category: "Outerwear",
    price: 299,
    rating: 4.7,
    reviews: 1204,
    stock: 22,
    image: "🫧",
    description:
      "Lightweight packable insulation with PrimaLoft® Gold Eco fill. Wind-resistant, water-repellent, and Fair Trade Certified.",
    colors: ["Black", "Navy", "Forge Grey", "Gypsum"],
    sizes: ["XS", "S", "M", "L", "XL", "XXL"],
    tags: ["insulation", "packable", "sustainable"],
  },
  {
    id: 5,
    name: "Carhartt WIP Medley Pant",
    brand: "Carhartt WIP",
    category: "Bottoms",
    price: 120,
    rating: 4.4,
    reviews: 567,
    stock: 31,
    image: "👖",
    description:
      "Relaxed-fit cargo trousers in durable cotton ripstop. Multiple utility pockets, belt loops, and adjustable hem.",
    colors: ["Ore", "Black", "Dusty H Green"],
    sizes: ["28", "30", "32", "34", "36"],
    tags: ["cargo", "workwear", "utility"],
  },
  {
    id: 6,
    name: "Stone Island Turtleneck",
    brand: "Stone Island",
    category: "Knitwear",
    price: 395,
    rating: 4.6,
    reviews: 178,
    stock: 9,
    image: "🧶",
    description:
      "Ghost piece turtleneck in premium lambswool blend. Signature compass badge on left arm. Made in Italy.",
    colors: ["Dove White", "Fog Grey", "Black"],
    sizes: ["S", "M", "L", "XL", "XXL"],
    tags: ["luxury", "knitwear", "italian"],
  },
  {
    id: 7,
    name: "Aesop Geranium Leaf Fragrance",
    brand: "Aesop",
    category: "Fragrance",
    price: 185,
    rating: 4.9,
    reviews: 445,
    stock: 18,
    image: "🫙",
    description:
      "Eau de parfum with geranium leaf, cardamom, and cedarwood. 50ml. Cruelty-free and vegan formulation.",
    colors: ["N/A"],
    sizes: ["50ml"],
    tags: ["fragrance", "vegan", "luxury"],
  },
  {
    id: 8,
    name: "Porter-Yoshida Tanker Backpack",
    brand: "Porter-Yoshida",
    category: "Bags",
    price: 580,
    rating: 4.8,
    reviews: 234,
    stock: 6,
    image: "🎒",
    description:
      "Iconic tanker backpack in nylon twill with flight satin lining. Japanese craftsmanship since 1962. Multiple compartments.",
    colors: ["Black", "Khaki"],
    sizes: ["One Size"],
    tags: ["japanese", "luxury", "backpack"],
  },
  {
    id: 9,
    name: "Lemaire Soft Game Jacket",
    brand: "Lemaire",
    category: "Outerwear",
    price: 1250,
    rating: 4.7,
    reviews: 89,
    stock: 3,
    image: "🧣",
    description:
      "Unstructured jacket in boiled wool. Relaxed silhouette, press-stud closures, and functional pockets. Made in France.",
    colors: ["Mushroom", "Stone", "Ink"],
    sizes: ["44", "46", "48", "50", "52"],
    tags: ["french", "luxury", "wool"],
  },
  {
    id: 10,
    name: "New Balance 1906R",
    brand: "New Balance",
    category: "Footwear",
    price: 160,
    rating: 4.5,
    reviews: 2341,
    stock: 45,
    image: "👟",
    description:
      "Retro-inspired running silhouette with ABZORB® cushioning. Pigskin and mesh upper, N-Ergy midsole.",
    colors: ["Sea Salt", "Black", "Silver Metallic"],
    sizes: ["7", "8", "9", "10", "11", "12", "13"],
    tags: ["retro", "running", "comfort"],
  },
  {
    id: 11,
    name: "Acronym P31A-DS Pants",
    brand: "Acronym",
    category: "Bottoms",
    price: 1200,
    rating: 4.9,
    reviews: 67,
    stock: 2,
    image: "🩱",
    description:
      "Gravity-seam cargo trousers in Schoeller® Dynatec. Detachable suspenders, side-zip pockets, and magnetic closures.",
    colors: ["Black"],
    sizes: ["S", "M", "L", "XL"],
    tags: ["techwear", "technical", "premium"],
  },
  {
    id: 12,
    name: "Kapital Boro Boro Ring Coat",
    brand: "Kapital",
    category: "Outerwear",
    price: 890,
    rating: 4.7,
    reviews: 43,
    stock: 5,
    image: "🪡",
    description:
      "Patchwork ring coat combining boro textile techniques with contemporary silhouette. Each piece is uniquely handcrafted in Okayama, Japan.",
    colors: ["Multi"],
    sizes: ["1", "2", "3"],
    tags: ["japanese", "artisan", "patchwork"],
  },
];

// ─── API Layer ───────────────────────────────────────────────────────────────
export const api = {
  searchProducts: async (query = "", category = "") => {
    await new Promise((r) => setTimeout(r, 180));
    let results = [...PRODUCTS_DB];
    if (query) {
      const q = query.toLowerCase();
      results = results.filter(
        (p) =>
          p.name.toLowerCase().includes(q) ||
          p.brand.toLowerCase().includes(q) ||
          p.tags.some((t) => t.toLowerCase().includes(q)),
      );
    }
    if (category && category !== "All") {
      results = results.filter((p) => p.category === category);
    }
    return {
      success: true,
      data: results,
      total: results.length,
      query,
      category,
    };
  },

  getProduct: async (id) => {
    await new Promise((r) => setTimeout(r, 100));
    const product = PRODUCTS_DB.find((p) => p.id === id);
    if (!product)
      return { success: false, status: 404, message: "Product not found" };
    return { success: true, data: product, status: 200 };
  },

  addToCart: async (productId, qty, color, size) => {
    await new Promise((r) => setTimeout(r, 120));
    const product = PRODUCTS_DB.find((p) => p.id === productId);
    if (!product) return { success: false, message: "Product not found" };
    if (!color || !size)
      return { success: false, message: "Color and size required" };
    if (qty < 1)
      return { success: false, message: "Quantity must be at least 1" };
    if (qty > product.stock)
      return { success: false, message: `Only ${product.stock} in stock` };
    return {
      success: true,
      data: {
        cartItem: { productId, qty, color, size, price: product.price * qty },
        message: "Added to cart",
      },
    };
  },

  validateProduct: (product) => {
    const errors = [];
    if (!product.id) errors.push("Product must have an id");
    if (!product.name) errors.push("Product must have a name");
    if (typeof product.price !== "number" || product.price <= 0)
      errors.push("Price must be a positive number");
    if (
      typeof product.rating !== "number" ||
      product.rating < 0 ||
      product.rating > 5
    )
      errors.push("Rating must be between 0 and 5");
    if (!Array.isArray(product.colors) || product.colors.length === 0)
      errors.push("Product must have at least one color");
    if (!Array.isArray(product.sizes) || product.sizes.length === 0)
      errors.push("Product must have at least one size");
    return { valid: errors.length === 0, errors };
  },
};

// ─── Testing Framework ───────────────────────────────────────────────────────
export class TestRunner {
  constructor() {
    this.results = [];
    this.startTime = null;
  }

  async run(name, fn) {
    const start = performance.now();
    try {
      await fn();
      const duration = performance.now() - start;
      this.results.push({ name, status: "pass", duration });
    } catch (err) {
      const duration = performance.now() - start;
      this.results.push({ name, status: "fail", duration, error: err.message });
    }
  }

  assert(condition, message) {
    if (!condition) throw new Error(message || "Assertion failed");
  }

  assertEqual(a, b, msg) {
    if (a !== b) throw new Error(msg || `Expected ${b}, got ${a}`);
  }

  assertContains(arr, val, msg) {
    if (!arr.includes(val))
      throw new Error(msg || `Array does not contain ${val}`);
  }

  assertHasKey(obj, key, msg) {
    if (!(key in obj)) throw new Error(msg || `Object missing key: ${key}`);
  }

  get summary() {
    const passed = this.results.filter((r) => r.status === "pass").length;
    const failed = this.results.filter((r) => r.status === "fail").length;
    const total = this.results.length;
    return {
      passed,
      failed,
      total,
      passRate: total > 0 ? Math.round((passed / total) * 100) : 0,
    };
  }
}

export async function runAllTests() {
  const runner = new TestRunner();

  // ── Search API Tests ──
  await runner.run(
    "Search: returns all products with empty query",
    async () => {
      const res = await api.searchProducts();
      runner.assert(res.success, "Response should succeed");
      runner.assert(Array.isArray(res.data), "Data should be an array");
      runner.assertEqual(
        res.data.length,
        PRODUCTS_DB.length,
        "Should return all products",
      );
    },
  );

  await runner.run("Search: filters by keyword (brand name)", async () => {
    const res = await api.searchProducts("Patagonia");
    runner.assert(res.success, "Response should succeed");
    runner.assert(res.data.length > 0, "Should find products");
    runner.assert(
      res.data.every((p) => p.brand.includes("Patagonia")),
      "All results should match brand",
    );
  });

  await runner.run("Search: filters by product name", async () => {
    const res = await api.searchProducts("Jacket");
    runner.assert(res.success, "Response should succeed");
    runner.assert(res.data.length > 0, "Should find products with Jacket");
    runner.assert(
      res.data.every((p) => p.name.toLowerCase().includes("jacket")),
      "All results should contain 'jacket'",
    );
  });

  await runner.run("Search: filters by category", async () => {
    const res = await api.searchProducts("", "Footwear");
    runner.assert(res.success, "Response should succeed");
    runner.assert(res.data.length > 0, "Should find footwear products");
    runner.assert(
      res.data.every((p) => p.category === "Footwear"),
      "All results should be Footwear",
    );
  });

  await runner.run("Search: returns empty array for no matches", async () => {
    const res = await api.searchProducts("nonexistent_xyz_product");
    runner.assert(res.success, "Response should succeed");
    runner.assertEqual(res.data.length, 0, "Should return empty array");
  });

  await runner.run("Search: returns correct response shape", async () => {
    const res = await api.searchProducts();
    runner.assertHasKey(res, "success", "Response should have success");
    runner.assertHasKey(res, "data", "Response should have data");
    runner.assertHasKey(res, "total", "Response should have total");
    runner.assertHasKey(res, "query", "Response should have query");
    runner.assertHasKey(res, "category", "Response should have category");
  });

  // ── Product Detail API Tests ──
  await runner.run("PDP: fetches valid product by ID", async () => {
    const res = await api.getProduct(1);
    runner.assert(res.success, "Response should succeed");
    runner.assertHasKey(res.data, "id", "Product should have id");
    runner.assertHasKey(res.data, "name", "Product should have name");
    runner.assertHasKey(res.data, "price", "Product should have price");
  });

  await runner.run("PDP: product ID matches requested ID", async () => {
    const res = await api.getProduct(5);
    runner.assert(res.success, "Response should succeed");
    runner.assertEqual(res.data.id, 5, "Product ID should match request");
  });

  await runner.run("PDP: returns 404 for nonexistent product", async () => {
    const res = await api.getProduct(9999);
    runner.assert(!res.success, "Response should fail");
    runner.assertEqual(res.status, 404, "Status should be 404");
  });

  await runner.run("PDP: price is a positive number", async () => {
    const res = await api.getProduct(1);
    runner.assert(
      typeof res.data.price === "number",
      "Price should be a number",
    );
    runner.assert(res.data.price > 0, "Price should be positive");
  });

  await runner.run("PDP: has all required product attributes", async () => {
    const res = await api.getProduct(1);
    const product = res.data;
    runner.assertHasKey(product, "colors", "Product should have colors");
    runner.assertHasKey(product, "sizes", "Product should have sizes");
    runner.assertHasKey(product, "stock", "Product should have stock");
    runner.assertHasKey(product, "rating", "Product should have rating");
  });

  // ── Cart API Tests ──
  await runner.run("Cart: add valid item to cart", async () => {
    const res = await api.addToCart(1, 2, "Black", "M");
    runner.assert(res.success, "Add to cart should succeed");
    runner.assertHasKey(res.data, "cartItem", "Response should have cartItem");
    runner.assertEqual(res.data.cartItem.qty, 2, "Quantity should match");
  });

  await runner.run("Cart: rejects add without color selection", async () => {
    const res = await api.addToCart(1, 1, "", "M");
    runner.assert(!res.success, "Should fail without color");
    runner.assert(res.message.includes("Color"), "Error should mention color");
  });

  await runner.run("Cart: rejects add without size selection", async () => {
    const res = await api.addToCart(1, 1, "Black", "");
    runner.assert(!res.success, "Should fail without size");
    runner.assert(res.message.includes("size"), "Error should mention size");
  });

  await runner.run("Cart: rejects quantity exceeding stock", async () => {
    const res = await api.addToCart(3, 100, "White", "39");
    runner.assert(!res.success, "Should fail with excess quantity");
    runner.assert(
      res.message.includes("stock") || res.message.includes("Only"),
      "Error should mention stock",
    );
  });

  await runner.run("Cart: rejects zero or negative quantity", async () => {
    const res = await api.addToCart(1, 0, "Black", "M");
    runner.assert(!res.success, "Should fail with qty 0");
  });

  await runner.run("Cart: calculates correct total price", async () => {
    const res = await api.addToCart(1, 3, "Black", "M");
    runner.assert(res.success, "Add to cart should succeed");
    runner.assertEqual(
      res.data.cartItem.price,
      599 * 3,
      "Total price should be qty * unit price",
    );
  });

  // ── Validation Tests ──
  await runner.run("Validation: validates all product attributes", async () => {
    const valid = {
      id: 1,
      name: "Test",
      price: 50,
      rating: 4.5,
      colors: ["Red"],
      sizes: ["M"],
    };
    const result = api.validateProduct(valid);
    runner.assert(result.valid, "Valid product should pass validation");
  });

  await runner.run(
    "Validation: rejects product with invalid rating",
    async () => {
      const invalid = {
        id: 1,
        name: "Test",
        price: 50,
        rating: 6,
        colors: ["Red"],
        sizes: ["M"],
      };
      const result = api.validateProduct(invalid);
      runner.assert(!result.valid, "Invalid rating should fail");
    },
  );

  return runner;
}

// ─── UI Components ───────────────────────────────────────────────────────────
const CATEGORIES = [
  "All",
  "Outerwear",
  "Footwear",
  "Bottoms",
  "Knitwear",
  "Fragrance",
  "Bags",
];

function StarRating({ rating }) {
  return (
    <div style={{ display: "flex", gap: "0.2rem", alignItems: "center" }}>
      {"★".repeat(Math.round(rating))}
      {"☆".repeat(5 - Math.round(rating))}
      <span style={{ fontSize: "0.75rem", marginLeft: "0.3rem" }}>
        {rating}
      </span>
    </div>
  );
}

function ProductCard({ product, onClick }) {
  return (
    <div className="product-card" onClick={onClick}>
      <div className="card-image">{product.image}</div>
      <div className="card-body">
        <div className="card-brand">{product.brand}</div>
        <div className="card-name">{product.name}</div>
        <div className="card-meta">
          <StarRating rating={product.rating} />
          <span className="card-reviews">({product.reviews})</span>
        </div>
        <div className="card-footer">
          <div className="card-price">${product.price}</div>
          <div
            className="card-stock"
            style={{ color: product.stock < 5 ? "#c05555" : "#4a9966" }}
          >
            {product.stock > 0 ? `${product.stock} left` : "Out of stock"}
          </div>
        </div>
      </div>
    </div>
  );
}

function ProductDetail({ product, onBack, onAddToCart }) {
  const [color, setColor] = React.useState("");
  const [size, setSize] = React.useState("");
  const [qty, setQty] = React.useState(1);
  const [message, setMessage] = React.useState("");

  const isValid = color && size && qty > 0 && qty <= product.stock;

  const handleAddToCart = async () => {
    const res = await api.addToCart(product.id, qty, color, size);
    if (res.success) {
      setMessage("success");
      onAddToCart(res.data.cartItem);
      setTimeout(() => setMessage(""), 2000);
    } else {
      setMessage(res.message || "Error adding to cart");
      setTimeout(() => setMessage(""), 3000);
    }
  };

  return (
    <div className="pdp">
      <button className="back-btn" onClick={onBack}>
        ← Back to products
      </button>
      <div className="pdp-inner">
        <div className="pdp-image">{product.image}</div>
        <div>
          <div className="pdp-brand">{product.brand}</div>
          <h1 className="pdp-name">{product.name}</h1>
          <div className="pdp-rating">
            <StarRating rating={product.rating} />
            <span className="pdp-reviews">{product.reviews} reviews</span>
          </div>
          <div className="pdp-price">${product.price}</div>
          <p className="pdp-desc">{product.description}</p>

          <div className="pdp-options">
            <div className="option-group">
              <label>COLOR</label>
              <div className="option-pills">
                {product.colors.map((c) => (
                  <button
                    key={c}
                    className={`pill ${color === c ? "pill-active" : ""}`}
                    onClick={() => setColor(c)}
                  >
                    {c}
                  </button>
                ))}
              </div>
            </div>

            <div className="option-group">
              <label>SIZE</label>
              <div className="option-pills">
                {product.sizes.map((s) => (
                  <button
                    key={s}
                    className={`pill ${size === s ? "pill-active" : ""}`}
                    onClick={() => setSize(s)}
                  >
                    {s}
                  </button>
                ))}
              </div>
            </div>

            <div className="option-group">
              <label>QUANTITY</label>
              <div className="qty-ctrl">
                <button onClick={() => setQty(Math.max(1, qty - 1))}>−</button>
                <span>{qty}</span>
                <button
                  onClick={() => setQty(Math.min(product.stock, qty + 1))}
                >
                  +
                </button>
              </div>
            </div>
          </div>

          <button
            className="atc-btn"
            onClick={handleAddToCart}
            disabled={!isValid}
          >
            Add to cart
          </button>

          {message === "success" && (
            <div className="atc-status atc-success">✓ Added to cart!</div>
          )}
          {message && message !== "success" && (
            <div className="atc-status atc-error">✗ {message}</div>
          )}

          <div className="pdp-tags">
            {product.tags.map((tag) => (
              <span key={tag} className="tag">
                {tag}
              </span>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

function TestPanel({ onClose }) {
  const [results, setResults] = React.useState(null);
  const [loading, setLoading] = React.useState(true);

  React.useEffect(() => {
    const runTests = async () => {
      setLoading(true);
      const runner = await runAllTests();
      setResults(runner);
      setLoading(false);
    };
    runTests();
  }, []);

  if (loading) {
    return (
      <div className="test-panel">
        <div className="test-loading">
          <div className="spinner"></div>
          Running tests...
        </div>
      </div>
    );
  }

  if (!results) return null;

  const groupedTests = {
    "Search API": results.results.filter((r) => r.name.includes("Search:")),
    "Product Detail": results.results.filter((r) => r.name.includes("PDP:")),
    "Cart Operations": results.results.filter((r) => r.name.includes("Cart:")),
    Validation: results.results.filter((r) => r.name.includes("Validation:")),
  };

  return (
    <div className="test-panel">
      <div className="test-header">
        <h2>Test Results</h2>
        <div className="test-actions">
          <button className="close-btn" onClick={onClose}>
            ×
          </button>
        </div>
      </div>

      <div className="test-summary">
        <div className="summary-stat pass">
          <div className="stat-num">{results.summary.passed}</div>
          <div className="stat-lbl">Passed</div>
        </div>
        <div className="summary-stat fail">
          <div className="stat-num">{results.summary.failed}</div>
          <div className="stat-lbl">Failed</div>
        </div>
        <div className="summary-stat total">
          <div className="stat-num">{results.summary.total}</div>
          <div className="stat-lbl">Total</div>
        </div>
        <div style={{ textAlign: "right" }}>
          <div style={{ fontSize: "1.4rem", fontWeight: "600" }}>
            {results.summary.passRate}%
          </div>
          <div className="summary-bar">
            <div
              className="bar-fill"
              style={{ width: `${results.summary.passRate}%` }}
            ></div>
          </div>
        </div>
      </div>

      <div className="test-groups">
        {Object.entries(groupedTests).map(
          ([group, tests]) =>
            tests.length > 0 && (
              <div key={group} className="test-group">
                <div className="group-title">{group}</div>
                {tests.map((test, i) => (
                  <div key={i} className={`test-result ${test.status}`}>
                    <div className="test-icon">
                      {test.status === "pass" ? "✓" : "✗"}
                    </div>
                    <div className="test-name">{test.name}</div>
                    <div className="test-ms">{test.duration.toFixed(1)}ms</div>
                    {test.error && (
                      <div className="test-error">{test.error}</div>
                    )}
                  </div>
                ))}
              </div>
            ),
        )}
      </div>
    </div>
  );
}

// ─── Main App ────────────────────────────────────────────────────────────────
export default function App() {
  const [products, setProducts] = React.useState([]);
  const [filteredProducts, setFilteredProducts] = React.useState([]);
  const [loading, setLoading] = React.useState(false);
  const [query, setQuery] = React.useState("");
  const [category, setCategory] = React.useState("All");
  const [selectedProduct, setSelectedProduct] = React.useState(null);
  const [cartCount, setCartCount] = React.useState(0);
  const [showTests, setShowTests] = React.useState(false);

  React.useEffect(() => {
    loadProducts();
  }, []);

  const loadProducts = async () => {
    setLoading(true);
    const res = await api.searchProducts();
    setProducts(res.data);
    setFilteredProducts(res.data);
    setLoading(false);
  };

  const handleSearch = async (e) => {
    const q = e.target.value;
    setQuery(q);
    setLoading(true);
    const res = await api.searchProducts(q, category);
    setFilteredProducts(res.data);
    setLoading(false);
  };

  const handleCategoryFilter = async (cat) => {
    setCategory(cat);
    setLoading(true);
    const res = await api.searchProducts(query, cat);
    setFilteredProducts(res.data);
    setLoading(false);
  };

  const handleClearFilters = async () => {
    setQuery("");
    setCategory("All");
    setLoading(true);
    const res = await api.searchProducts("", "All");
    setFilteredProducts(res.data);
    setLoading(false);
  };

  const handleAddToCart = (item) => {
    setCartCount((c) => c + item.qty);
  };

  if (selectedProduct) {
    return (
      <div className="app">
        <style>{CSS}</style>
        <ProductDetail
          product={selectedProduct}
          onBack={() => setSelectedProduct(null)}
          onAddToCart={handleAddToCart}
        />
      </div>
    );
  }

  if (showTests) {
    return (
      <div className="app">
        <style>{CSS}</style>
        <div className="header">
          <div className="header-left">
            <div className="logo">SPEC-DRIVEN</div>
            <div className="logo-sub">Test Results</div>
          </div>
          <button className="test-badge" onClick={() => setShowTests(false)}>
            ← Back
          </button>
        </div>
        <TestPanel onClose={() => setShowTests(false)} />
      </div>
    );
  }

  return (
    <div className="app">
      <style>{CSS}</style>

      <div className="header">
        <div className="header-left">
          <div className="logo">SPEC-DRIVEN</div>
          <div className="logo-sub">Ecommerce</div>
        </div>
        <div className="header-right">
          <button className="test-badge" onClick={() => setShowTests(true)}>
            🧪 Test
          </button>
          <button className="cart-badge">
            🛒 <span className="cart-count">{cartCount}</span>
          </button>
        </div>
      </div>

      <div className="main">
        <div className="hero">
          <h1 className="hero-title">Spec-Driven Commerce</h1>
          <p className="hero-sub">Search, discover, and add to cart</p>
        </div>

        <div className="search-bar">
          <span className="search-icon">🔍</span>
          <input
            className="search-input"
            type="text"
            placeholder="Search by brand, name, or tag..."
            value={query}
            onChange={handleSearch}
          />
          {query && (
            <button
              className="clear-btn"
              onClick={() => setQuery("")}
              title="Clear search"
            >
              ×
            </button>
          )}
        </div>

        <div className="categories">
          {CATEGORIES.map((cat) => (
            <button
              key={cat}
              className={`cat-btn ${category === cat ? "cat-active" : ""}`}
              onClick={() => handleCategoryFilter(cat)}
            >
              {cat}
            </button>
          ))}
        </div>

        {(query || category !== "All") && (
          <div className="results-meta">
            <span>Showing {filteredProducts.length} results</span>
            <button className="clear-filters" onClick={handleClearFilters}>
              Clear filters
            </button>
          </div>
        )}

        {loading ? (
          <div className="loading-grid">
            {[...Array(6)].map((_, i) => (
              <div key={i} className="skeleton"></div>
            ))}
          </div>
        ) : filteredProducts.length > 0 ? (
          <div className="product-grid">
            {filteredProducts.map((product) => (
              <ProductCard
                key={product.id}
                product={product}
                onClick={() => setSelectedProduct(product)}
              />
            ))}
          </div>
        ) : (
          <div className="empty-state">
            <div className="empty-emoji">◯</div>
            <div className="empty-msg">No products found</div>
            <div className="empty-sub">
              Try adjusting your search or filters
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

// ─── Styles ──────────────────────────────────────────────────────────────────
const CSS = `
  @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Mono:wght@300;400;500&display=swap');

  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
  :root {
    --bg: #0d0d0b;
    --surface: #141412;
    --border: #2a2a26;
    --text: #e8e6df;
    --muted: #7a7870;
    --accent: #c8b560;
    --accent2: #e8e6df;
    --pass: #4a9966;
    --fail: #c05555;
    --radius: 4px;
  }
  body { background: var(--bg); color: var(--text); font-family: 'DM Mono', monospace; }
  .app { min-height: 100vh; }

  /* Header */
  .header { display: flex; justify-content: space-between; align-items: center; padding: 1.25rem 2rem; border-bottom: 1px solid var(--border); position: sticky; top: 0; background: var(--bg); z-index: 100; }
  .header-left { display: flex; align-items: baseline; gap: 0.5rem; }
  .logo { font-family: 'DM Serif Display', serif; font-size: 1.5rem; letter-spacing: 0.12em; color: var(--accent); }
  .logo-sub { font-size: 0.65rem; letter-spacing: 0.3em; color: var(--muted); text-transform: uppercase; }
  .header-right { display: flex; gap: 0.75rem; align-items: center; }
  .test-badge { background: #1a1a18; border: 1px solid var(--border); color: var(--muted); padding: 0.4rem 0.8rem; border-radius: var(--radius); cursor: pointer; font-family: 'DM Mono', monospace; font-size: 0.75rem; transition: all 0.2s; }
  .test-badge:hover { border-color: var(--accent); color: var(--accent); }
  .cart-badge { background: var(--accent); border: none; color: #0d0d0b; padding: 0.4rem 0.9rem; border-radius: var(--radius); cursor: pointer; font-family: 'DM Mono', monospace; font-size: 0.8rem; font-weight: 500; transition: transform 0.15s; }
  .cart-badge.flash { transform: scale(1.2); }
  .cart-count { font-weight: 600; }

  /* Main */
  .main { max-width: 1200px; margin: 0 auto; padding: 2rem; }
  .hero { text-align: center; padding: 3rem 0 2rem; }
  .hero-title { font-family: 'DM Serif Display', serif; font-size: clamp(2.5rem, 6vw, 4.5rem); color: var(--accent); letter-spacing: -0.02em; margin-bottom: 0.5rem; }
  .hero-sub { color: var(--muted); font-size: 0.8rem; letter-spacing: 0.15em; text-transform: uppercase; }

  /* Search */
  .search-bar { display: flex; align-items: center; gap: 0.75rem; background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 0.75rem 1rem; margin-bottom: 1.25rem; transition: border-color 0.2s; }
  .search-bar:focus-within { border-color: var(--accent); }
  .search-icon { font-size: 1.2rem; color: var(--muted); }
  .search-input { flex: 1; background: none; border: none; outline: none; color: var(--text); font-family: 'DM Mono', monospace; font-size: 0.9rem; }
  .search-input::placeholder { color: var(--muted); }
  .clear-btn { background: none; border: none; color: var(--muted); cursor: pointer; font-size: 1.2rem; line-height: 1; }

  /* Categories */
  .categories { display: flex; gap: 0.5rem; flex-wrap: wrap; margin-bottom: 1.5rem; }
  .cat-btn { background: none; border: 1px solid var(--border); color: var(--muted); padding: 0.35rem 0.85rem; border-radius: 100px; cursor: pointer; font-family: 'DM Mono', monospace; font-size: 0.72rem; letter-spacing: 0.05em; transition: all 0.15s; }
  .cat-btn:hover { border-color: var(--accent); color: var(--accent); }
  .cat-active { border-color: var(--accent) !important; color: var(--accent) !important; background: rgba(200,181,96,0.08) !important; }

  /* Results meta */
  .results-meta { display: flex; justify-content: space-between; align-items: center; font-size: 0.75rem; color: var(--muted); margin-bottom: 1.25rem; }
  .clear-filters { background: none; border: none; color: var(--accent); cursor: pointer; font-family: 'DM Mono', monospace; font-size: 0.75rem; text-decoration: underline; }

  /* Product Grid */
  .product-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 1.25rem; }
  .product-card { background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); overflow: hidden; cursor: pointer; transition: border-color 0.2s, transform 0.2s; }
  .product-card:hover { border-color: var(--accent); transform: translateY(-2px); }
  .card-image { font-size: 4rem; text-align: center; padding: 2rem; background: #111110; }
  .card-body { padding: 1rem; }
  .card-brand { font-size: 0.65rem; letter-spacing: 0.15em; text-transform: uppercase; color: var(--accent); margin-bottom: 0.25rem; }
  .card-name { font-family: 'DM Serif Display', serif; font-size: 1rem; color: var(--text); margin-bottom: 0.5rem; line-height: 1.3; }
  .card-meta { display: flex; align-items: center; gap: 0.4rem; margin-bottom: 0.75rem; }
  .card-reviews { font-size: 0.7rem; color: var(--muted); }
  .card-footer { display: flex; justify-content: space-between; align-items: center; }
  .card-price { font-size: 1rem; font-weight: 500; color: var(--text); }
  .card-stock { font-size: 0.68rem; }

  /* Skeletons */
  .loading-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 1.25rem; }
  .skeleton { height: 300px; background: var(--surface); border-radius: var(--radius); animation: pulse 1.5s ease-in-out infinite; }
  @keyframes pulse { 0%,100%{opacity:0.5} 50%{opacity:1} }

  /* Empty state */
  .empty-state { text-align: center; padding: 5rem 2rem; }
  .empty-emoji { font-size: 3rem; color: var(--muted); margin-bottom: 1rem; font-family: 'DM Serif Display', serif; }
  .empty-msg { font-size: 1.1rem; color: var(--text); margin-bottom: 0.5rem; }
  .empty-sub { font-size: 0.8rem; color: var(--muted); }

  /* PDP */
  .pdp { max-width: 1100px; margin: 0 auto; padding: 2rem; }
  .back-btn { background: none; border: 1px solid var(--border); color: var(--muted); padding: 0.4rem 0.9rem; border-radius: var(--radius); cursor: pointer; font-family: 'DM Mono', monospace; font-size: 0.8rem; margin-bottom: 2rem; transition: all 0.15s; }
  .back-btn:hover { border-color: var(--accent); color: var(--accent); }
  .pdp-inner { display: grid; grid-template-columns: 1fr 1fr; gap: 4rem; }
  @media(max-width:700px){ .pdp-inner{grid-template-columns:1fr;gap:2rem;} }
  .pdp-image { background: #111110; border-radius: var(--radius); display: flex; align-items: center; justify-content: center; font-size: 8rem; aspect-ratio: 1; border: 1px solid var(--border); }
  .pdp-brand { font-size: 0.7rem; letter-spacing: 0.2em; text-transform: uppercase; color: var(--accent); margin-bottom: 0.5rem; }
  .pdp-name { font-family: 'DM Serif Display', serif; font-size: 2rem; line-height: 1.2; margin-bottom: 0.75rem; }
  .pdp-rating { display: flex; align-items: center; gap: 0.5rem; margin-bottom: 1rem; }
  .pdp-reviews { font-size: 0.75rem; color: var(--muted); }
  .pdp-price { font-size: 1.8rem; font-weight: 400; margin-bottom: 1rem; color: var(--accent); font-family: 'DM Serif Display', serif; }
  .pdp-desc { font-size: 0.8rem; color: var(--muted); line-height: 1.7; margin-bottom: 1.5rem; }
  .pdp-options { display: flex; flex-direction: column; gap: 1rem; margin-bottom: 1.5rem; }
  .option-group label { font-size: 0.65rem; letter-spacing: 0.15em; text-transform: uppercase; color: var(--muted); display: block; margin-bottom: 0.5rem; }
  .option-pills { display: flex; flex-wrap: wrap; gap: 0.4rem; }
  .pill { background: none; border: 1px solid var(--border); color: var(--muted); padding: 0.3rem 0.7rem; border-radius: var(--radius); cursor: pointer; font-family: 'DM Mono', monospace; font-size: 0.75rem; transition: all 0.15s; }
  .pill:hover { border-color: var(--accent); color: var(--accent); }
  .pill-active { border-color: var(--accent) !important; color: var(--accent) !important; background: rgba(200,181,96,0.08) !important; }
  .qty-ctrl { display: flex; align-items: center; gap: 0; }
  .qty-ctrl button { background: var(--surface); border: 1px solid var(--border); color: var(--text); width: 2rem; height: 2rem; cursor: pointer; font-size: 1rem; transition: all 0.15s; }
  .qty-ctrl button:hover { border-color: var(--accent); color: var(--accent); }
  .qty-ctrl span { background: none; border: 1px solid var(--border); border-left: none; border-right: none; width: 2.5rem; height: 2rem; display: flex; align-items: center; justify-content: center; font-size: 0.85rem; }
  .atc-btn { width: 100%; padding: 0.9rem; background: var(--accent); color: #0d0d0b; border: none; border-radius: var(--radius); cursor: pointer; font-family: 'DM Mono', monospace; font-size: 0.85rem; font-weight: 500; letter-spacing: 0.08em; text-transform: uppercase; transition: opacity 0.2s; margin-bottom: 0.75rem; }
  .atc-btn:hover { opacity: 0.9; }
  .atc-btn:disabled { opacity: 0.5; cursor: not-allowed; }
  .atc-status { padding: 0.6rem 0.9rem; border-radius: var(--radius); font-size: 0.78rem; margin-bottom: 1rem; }
  .atc-success { background: rgba(74,153,102,0.15); border: 1px solid var(--pass); color: var(--pass); }
  .atc-error { background: rgba(192,85,85,0.15); border: 1px solid var(--fail); color: var(--fail); }
  .pdp-tags { display: flex; flex-wrap: wrap; gap: 0.4rem; }
  .tag { font-size: 0.65rem; color: var(--muted); background: var(--surface); border: 1px solid var(--border); padding: 0.2rem 0.5rem; border-radius: 100px; }

  /* Test Panel */
  .test-panel { max-width: 820px; margin: 2rem auto; padding: 0 2rem 3rem; }
  .test-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.5rem; }
  .test-header h2 { font-family: 'DM Serif Display', serif; font-size: 1.6rem; color: var(--text); }
  .test-actions { display: flex; gap: 0.5rem; }
  .rerun-btn { background: none; border: 1px solid var(--border); color: var(--muted); padding: 0.4rem 0.9rem; border-radius: var(--radius); cursor: pointer; font-family: 'DM Mono', monospace; font-size: 0.75rem; transition: all 0.15s; }
  .rerun-btn:hover { border-color: var(--accent); color: var(--accent); }
  .rerun-btn:disabled { opacity: 0.4; cursor: not-allowed; }
  .close-btn { background: none; border: 1px solid var(--border); color: var(--muted); width: 2rem; height: 2rem; border-radius: var(--radius); cursor: pointer; font-size: 1rem; }
  .test-loading { display: flex; align-items: center; gap: 1rem; padding: 3rem; color: var(--muted); font-size: 0.8rem; }
  .spinner { width: 1rem; height: 1rem; border: 2px solid var(--border); border-top-color: var(--accent); border-radius: 50%; animation: spin 0.7s linear infinite; }
  @keyframes spin { to { transform: rotate(360deg); } }
  .test-summary { display: grid; grid-template-columns: auto auto auto 1fr; align-items: center; gap: 1.5rem; background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 1.25rem 1.5rem; margin-bottom: 1.5rem; }
  .summary-stat { display: flex; flex-direction: column; align-items: center; }
  .stat-num { font-family: 'DM Serif Display', serif; font-size: 1.8rem; line-height: 1; }
  .stat-lbl { font-size: 0.65rem; letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); }
  .summary-stat.pass .stat-num { color: var(--pass); }
  .summary-stat.fail .stat-num { color: var(--fail); }
  .summary-stat.total .stat-num { color: var(--text); }
  .summary-bar { background: var(--border); border-radius: 100px; height: 6px; overflow: hidden; }
  .bar-fill { height: 100%; background: var(--pass); border-radius: 100px; transition: width 0.8s ease; }
  .test-groups { display: flex; flex-direction: column; gap: 1.5rem; }
  .test-group { background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); overflow: hidden; }
  .group-title { font-size: 0.68rem; letter-spacing: 0.2em; text-transform: uppercase; color: var(--accent); padding: 0.75rem 1.25rem; border-bottom: 1px solid var(--border); background: rgba(200,181,96,0.04); }
  .test-result { display: grid; grid-template-columns: 1.5rem 1fr auto; align-items: start; gap: 0.5rem; padding: 0.65rem 1.25rem; border-bottom: 1px solid var(--border); font-size: 0.78rem; }
  .test-result:last-child { border-bottom: none; }
  .test-result.pass { color: var(--text); }
  .test-result.fail { background: rgba(192,85,85,0.05); }
  .test-icon { font-weight: bold; }
  .test-result.pass .test-icon { color: var(--pass); }
  .test-result.fail .test-icon { color: var(--fail); }
  .test-name { color: var(--text); line-height: 1.4; }
  .test-ms { color: var(--muted); font-size: 0.68rem; white-space: nowrap; }
  .test-error { grid-column: 2 / -1; color: var(--fail); font-size: 0.72rem; padding-top: 0.25rem; opacity: 0.85; }
`;
