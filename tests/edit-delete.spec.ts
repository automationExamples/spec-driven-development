import { test, expect } from "@playwright/test";
import { clearAllExpenses, createExpense } from "./helpers";

const API = "http://localhost:8000";

test.beforeEach(async () => {
  await clearAllExpenses();
});

test("can edit the amount of an existing expense", async ({ page }) => {
  await createExpense({ amount: 12.00, category: "food", description: "Pizza" });

  await page.goto("/");
  await page.getByTestId("btn-edit").first().click();

  const amountInput = page.getByTestId("input-amount").last();
  await amountInput.clear();
  await amountInput.fill("20.00");
  await page.getByTestId("btn-submit").last().click();

  await expect(page.getByTestId("expense-amount").first()).toHaveText("$20.00");
});

test("can change the category of an expense", async ({ page }) => {
  await createExpense({ amount: 5.00, category: "food", description: "Snack" });

  await page.goto("/");
  await page.getByTestId("btn-edit").first().click();

  await page.getByTestId("input-category").last().selectOption("health");
  await page.getByTestId("btn-submit").last().click();

  await expect(page.getByTestId("category-badge").first()).toContainText("health");
});

test("edited values reflect immediately in the list", async ({ page }) => {
  await createExpense({ amount: 50.00, category: "shopping", description: "Shirt" });

  await page.goto("/");
  await page.getByTestId("btn-edit").first().click();

  await page.getByTestId("input-description").last().fill("Updated shirt");
  const amountInput = page.getByTestId("input-amount").last();
  await amountInput.clear();
  await amountInput.fill("45.00");
  await page.getByTestId("btn-submit").last().click();

  await expect(page.getByTestId("expense-description").first()).toHaveText("Updated shirt");
  await expect(page.getByTestId("expense-amount").first()).toHaveText("$45.00");
});

test("can cancel editing without saving changes", async ({ page }) => {
  await createExpense({ amount: 30.00, category: "bills", description: "Electric" });

  await page.goto("/");
  await page.getByTestId("btn-edit").first().click();

  const amountInput = page.getByTestId("input-amount").last();
  await amountInput.clear();
  await amountInput.fill("999.00");
  await page.getByTestId("btn-cancel").click();

  await expect(page.getByTestId("expense-amount").first()).toHaveText("$30.00");
});

test("can delete an expense", async ({ page }) => {
  await createExpense({ amount: 7.00, category: "other", description: "Misc item" });

  await page.goto("/");
  await expect(page.getByTestId("expense-item")).toHaveCount(1);

  await page.getByTestId("btn-delete").first().click();

  await expect(page.getByTestId("empty-state")).toBeVisible();
});

test("deleted expense no longer appears in the list", async ({ page }) => {
  await createExpense({ amount: 5.00, category: "food", description: "Coffee" });
  await createExpense({ amount: 15.00, category: "food", description: "Dinner" });

  await page.goto("/");
  await expect(page.getByTestId("expense-item")).toHaveCount(2);

  await page.getByTestId("btn-delete").first().click();

  await expect(page.getByTestId("expense-item")).toHaveCount(1);
});

test("editing a non-existent expense returns 404", async ({ request }) => {
  const res = await request.patch(`${API}/expenses/999999`, {
    data: { amount: 10.00 },
  });
  expect(res.status()).toBe(404);
});

test("deleting a non-existent expense returns 404", async ({ request }) => {
  const res = await request.delete(`${API}/expenses/999999`);
  expect(res.status()).toBe(404);
});

test("invalid amount on edit returns 422", async ({ request }) => {
  const expense = await createExpense({ amount: 5.00, category: "food", description: "Test" });

  const res = await request.patch(`${API}/expenses/${expense.id}`, {
    data: { amount: -10 },
  });
  expect(res.status()).toBe(422);
});

