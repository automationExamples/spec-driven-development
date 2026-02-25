import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "./tests",
  timeout: 30_000,
  retries: 0,
  workers: 1,           // sequential — all tests share one SQLite DB
  reporter: [
    ["list"],
    ["html", { open: "never" }],
    ["./tests/cucumber-reporter.ts", { outputDir: "cucumber-report" }],
  ],

  use: {
    baseURL: "http://localhost:5173",
    headless: false,    // headed so you can watch
    screenshot: "only-on-failure",
  },

  webServer: [
    {
      command: "venv\\Scripts\\uvicorn main:app --port 8000",
      cwd: "./backend",
      url: "http://localhost:8000/expenses",
      reuseExistingServer: true,
      timeout: 15_000,
    },
    {
      command: "npx vite preview --port 5173",
      cwd: "./frontend",
      url: "http://localhost:5173",
      reuseExistingServer: true,
      timeout: 15_000,
    },
  ],
});

