import { test, expect } from "@playwright/test";
import { clearAllExpenses, createExpense } from "./helpers";

test.beforeEach(async () => {
  await clearAllExpenses();
});

test("shows empty state when no expenses exist", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByTestId("empty-state")).toBeVisible();
  await expect(page.getByTestId("empty-state")).toContainText("No expenses");
});

test("expenses appear in the list on page load", async ({ page }) => {
  await createExpense({ amount: 15.0, category: "food", description: "Breakfast" });
  await createExpense({ amount: 8.50, category: "transport", description: "Bus fare" });

  await page.goto("/");

  const items = page.getByTestId("expense-item");
  await expect(items).toHaveCount(2);
});

test("each expense shows the date field in the list", async ({ page }) => {
  await createExpense({ amount: 12.00, category: "food", description: "Dated item", date: "2024-03-15" });

  await page.goto("/");

  const item = page.getByTestId("expense-item").first();
  await expect(item.getByTestId("expense-date")).toHaveText("2024-03-15");
});

test("expenses are sorted by date descending (newest first)", async ({ page }) => {
  await createExpense({ amount: 10, category: "food", description: "Older", date: "2024-01-01" });
  await createExpense({ amount: 20, category: "food", description: "Newer", date: "2024-06-01" });

  await page.goto("/");

  const descriptions = page.getByTestId("expense-description");
  await expect(descriptions.first()).toHaveText("Newer");
  await expect(descriptions.nth(1)).toHaveText("Older");
});

