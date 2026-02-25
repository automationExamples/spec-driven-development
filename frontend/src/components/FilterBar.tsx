import { useEffect, useRef, useState } from "react";
import { Category, CATEGORIES } from "../api";

interface Props {
  activeCategory: string;
  onCategoryChange: (cat: string) => void;
  onSearch: (term: string) => void;
}

const CATEGORY_LABELS: Record<string, string> = {
  food: "🍔 Food",
  transport: "🚗 Transport",
  entertainment: "🎬 Entertainment",
  shopping: "🛍️ Shopping",
  health: "💊 Health",
  bills: "🧾 Bills",
  other: "📦 Other",
};

export default function FilterBar({ activeCategory, onCategoryChange, onSearch }: Props) {
  const [search, setSearch] = useState("");
  const debounceRef = useRef<ReturnType<typeof setTimeout> | null>(null);

  const handleSearch = (val: string) => {
    setSearch(val);
    if (debounceRef.current) clearTimeout(debounceRef.current);
    debounceRef.current = setTimeout(() => onSearch(val), 300);
  };

  useEffect(() => {
    return () => {
      if (debounceRef.current) clearTimeout(debounceRef.current);
    };
  }, []);

  return (
    <div className="filter-bar">
      <div className="category-tabs">
        <button
          className={`tab ${activeCategory === "" ? "active" : ""}`}
          onClick={() => onCategoryChange("")}
          data-testid="tab-all"
        >
          All
        </button>
        {CATEGORIES.map((cat: Category) => (
          <button
            key={cat}
            className={`tab ${activeCategory === cat ? "active" : ""}`}
            onClick={() => onCategoryChange(cat)}
            data-testid={`tab-${cat}`}
          >
            {CATEGORY_LABELS[cat]}
          </button>
        ))}
      </div>
      <input
        className="search-input"
        type="text"
        placeholder="Search expenses…"
        value={search}
        onChange={(e) => handleSearch(e.target.value)}
        data-testid="search-input"
      />
    </div>
  );
}

