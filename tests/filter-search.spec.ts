import { test, expect } from "@playwright/test";
import { clearAllExpenses, createExpense } from "./helpers";

test.beforeEach(async () => {
  await clearAllExpenses();
  await createExpense({ amount: 10.00, category: "food", description: "Sushi lunch" });
  await createExpense({ amount: 25.00, category: "transport", description: "Uber ride" });
  await createExpense({ amount: 50.00, category: "entertainment", description: "Cinema ticket" });
});

// --- Filter tests ---

test("clicking a category tab shows only that category's expenses", async ({ page }) => {
  await page.goto("/");
  await page.getByTestId("tab-food").click();

  const items = page.getByTestId("expense-item");
  await expect(items).toHaveCount(1);
  await expect(items.first().getByTestId("category-badge")).toContainText("food");
});

test("clicking All restores the full list", async ({ page }) => {
  await page.goto("/");
  await page.getByTestId("tab-food").click();
  await expect(page.getByTestId("expense-item")).toHaveCount(1);

  await page.getByTestId("tab-all").click();
  await expect(page.getByTestId("expense-item")).toHaveCount(3);
});

test("switching between categories updates the list", async ({ page }) => {
  await page.goto("/");

  await page.getByTestId("tab-transport").click();
  await expect(page.getByTestId("expense-item")).toHaveCount(1);
  await expect(page.getByTestId("expense-description").first()).toHaveText("Uber ride");

  await page.getByTestId("tab-entertainment").click();
  await expect(page.getByTestId("expense-item")).toHaveCount(1);
  await expect(page.getByTestId("expense-description").first()).toHaveText("Cinema ticket");
});

// --- Search tests ---

test("search returns matching expenses by description", async ({ page }) => {
  await page.goto("/");
  await page.getByTestId("search-input").fill("Sushi");
  await page.waitForTimeout(400); // wait for debounce

  const items = page.getByTestId("expense-item");
  await expect(items).toHaveCount(1);
  await expect(items.first().getByTestId("expense-description")).toHaveText("Sushi lunch");
});

test("search is case-insensitive", async ({ page }) => {
  await page.goto("/");
  await page.getByTestId("search-input").fill("sushi");
  await page.waitForTimeout(400);

  await expect(page.getByTestId("expense-item")).toHaveCount(1);
});

test("no results shows empty state", async ({ page }) => {
  await page.goto("/");
  await page.getByTestId("search-input").fill("zzznomatch");
  await page.waitForTimeout(400);

  await expect(page.getByTestId("empty-state")).toBeVisible();
});

test("search and category filter work together", async ({ page }) => {
  // Existing data: Sushi lunch (food), Uber ride (transport), Cinema ticket (entertainment)
  // Add another food expense so food tab has 2 items
  await createExpense({ amount: 8.00, category: "food", description: "Sushi dinner" });

  await page.goto("/");

  // Filter to food category — should see "Sushi lunch" and "Sushi dinner"
  await page.getByTestId("tab-food").click();
  await expect(page.getByTestId("expense-item")).toHaveCount(2);

  // Now also search for "lunch" within food
  await page.getByTestId("search-input").fill("lunch");
  await page.waitForTimeout(400);

  // Only "Sushi lunch" should remain
  await expect(page.getByTestId("expense-item")).toHaveCount(1);
  await expect(page.getByTestId("expense-description").first()).toHaveText("Sushi lunch");
});

test("clearing search restores the list", async ({ page }) => {
  await page.goto("/");
  await page.getByTestId("search-input").fill("Sushi");
  await page.waitForTimeout(400);
  await expect(page.getByTestId("expense-item")).toHaveCount(1);

  await page.getByTestId("search-input").clear();
  await page.waitForTimeout(400);
  await expect(page.getByTestId("expense-item")).toHaveCount(3);
});

