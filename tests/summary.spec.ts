import { test, expect } from "@playwright/test";
import { clearAllExpenses, createExpense } from "./helpers";

test.beforeEach(async () => {
  await clearAllExpenses();
});

test("grand total updates when an expense is added", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByTestId("summary-total")).toHaveText("$0.00");

  await page.getByTestId("input-amount").fill("42.00");
  await page.getByTestId("input-category").selectOption("food");
  await page.getByTestId("btn-submit").click();

  await expect(page.getByTestId("summary-total")).toHaveText("$42.00");
});

test("category total updates when an expense is added", async ({ page }) => {
  await page.goto("/");

  await page.getByTestId("input-amount").fill("18.50");
  await page.getByTestId("input-category").selectOption("transport");
  await page.getByTestId("btn-submit").click();

  await expect(page.getByTestId("summary-cat-transport")).toBeVisible();
  await expect(page.getByTestId("summary-amount-transport")).toHaveText("$18.50");
});

test("grand total updates when an expense is deleted", async ({ page }) => {
  await createExpense({ amount: 30.00, category: "health", description: "Vitamins" });
  await createExpense({ amount: 20.00, category: "food", description: "Groceries" });

  await page.goto("/");
  await expect(page.getByTestId("summary-total")).toHaveText("$50.00");

  await page.getByTestId("btn-delete").first().click();

  // After deleting one expense, total should reduce
  const total = page.getByTestId("summary-total");
  await expect(total).not.toHaveText("$50.00");
});

test("category row disappears from summary when all expenses in that category are deleted", async ({ page }) => {
  await createExpense({ amount: 15.00, category: "bills", description: "Phone bill" });

  await page.goto("/");
  await expect(page.getByTestId("summary-cat-bills")).toBeVisible();

  await page.getByTestId("btn-delete").first().click();

  await expect(page.getByTestId("summary-cat-bills")).not.toBeVisible();
  await expect(page.getByTestId("summary-total")).toHaveText("$0.00");
});

test("summary totals update when an expense is edited", async ({ page }) => {
  await createExpense({ amount: 40.00, category: "food", description: "Groceries" });

  await page.goto("/");
  await expect(page.getByTestId("summary-total")).toHaveText("$40.00");
  await expect(page.getByTestId("summary-amount-food")).toHaveText("$40.00");

  await page.getByTestId("btn-edit").first().click();
  const amountInput = page.getByTestId("input-amount").last();
  await amountInput.clear();
  await amountInput.fill("60.00");
  await page.getByTestId("btn-submit").last().click();

  await expect(page.getByTestId("summary-total")).toHaveText("$60.00");
  await expect(page.getByTestId("summary-amount-food")).toHaveText("$60.00");
});

test("summary shows totals per category for multiple expenses", async ({ page }) => {
  await createExpense({ amount: 10.00, category: "food", description: "Lunch" });
  await createExpense({ amount: 5.00, category: "food", description: "Snack" });
  await createExpense({ amount: 20.00, category: "shopping", description: "Shirt" });

  await page.goto("/");

  await expect(page.getByTestId("summary-total")).toHaveText("$35.00");
  await expect(page.getByTestId("summary-amount-food")).toHaveText("$15.00");
  await expect(page.getByTestId("summary-amount-shopping")).toHaveText("$20.00");
});

