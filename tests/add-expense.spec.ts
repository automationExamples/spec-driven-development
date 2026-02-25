import { test, expect } from "@playwright/test";
import { clearAllExpenses, createExpense, today } from "./helpers";

test.beforeEach(async () => {
  await clearAllExpenses();
});

test("can add an expense with amount, category, and description", async ({ page }) => {
  await page.goto("/");

  await page.getByTestId("input-amount").fill("25.50");
  await page.getByTestId("input-category").selectOption("food");
  await page.getByTestId("input-description").fill("Lunch at cafe");
  await page.getByTestId("input-date").fill(today);
  await page.getByTestId("btn-submit").click();

  await expect(page.getByTestId("expense-list")).toBeVisible();
  const item = page.getByTestId("expense-item").first();
  await expect(item.getByTestId("expense-amount")).toHaveText("$25.50");
  await expect(item.getByTestId("expense-description")).toHaveText("Lunch at cafe");
  await expect(item.getByTestId("category-badge")).toContainText("food");
});

test("can add an expense without description", async ({ page }) => {
  await page.goto("/");

  await page.getByTestId("input-amount").fill("10.00");
  await page.getByTestId("input-category").selectOption("transport");
  await page.getByTestId("btn-submit").click();

  await expect(page.getByTestId("expense-item").first().getByTestId("expense-amount")).toHaveText("$10.00");
});

test("shows validation error for missing amount", async ({ page }) => {
  await page.goto("/");

  await page.getByTestId("input-description").fill("No amount");
  await page.getByTestId("btn-submit").click();

  await expect(page.getByRole("alert")).toBeVisible();
  await expect(page.getByRole("alert")).toContainText("positive");
});

test("shows validation error for zero amount", async ({ page }) => {
  await page.goto("/");

  await page.getByTestId("input-amount").fill("0");
  await page.getByTestId("btn-submit").click();

  await expect(page.getByRole("alert")).toBeVisible();
  await expect(page.getByRole("alert")).toContainText("positive");
});

test("shows validation error for negative amount", async ({ page }) => {
  await page.goto("/");

  await page.getByTestId("input-amount").fill("-5");
  await page.getByTestId("btn-submit").click();

  await expect(page.getByRole("alert")).toBeVisible();
  await expect(page.getByRole("alert")).toContainText("positive");
});

test("date defaults to today when not provided", async () => {
  const expense = await createExpense({ amount: 5.00, category: "food" });
  expect(expense.date).toBe(today);
});

test("expense persists across page reload", async ({ page }) => {
  await createExpense({ amount: 99.99, category: "shopping", description: "Persist test" });

  await page.goto("/");
  await expect(page.getByTestId("expense-item")).toHaveCount(1);
  await expect(page.getByTestId("expense-description").first()).toHaveText("Persist test");

  await page.reload();

  await expect(page.getByTestId("expense-item")).toHaveCount(1);
  await expect(page.getByTestId("expense-description").first()).toHaveText("Persist test");
});

