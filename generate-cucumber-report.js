const report = require("multiple-cucumber-html-reporter");

const fs = require("fs");
const path = require("path");
const browsersJson = JSON.parse(
  fs.readFileSync(
    path.resolve(__dirname, "node_modules/playwright-core/browsers.json"),
    "utf-8"
  )
);
const chromium = browsersJson.browsers.find((b) => b.name === "chromium");
const BROWSER_VERSION = chromium ? chromium.browserVersion : "unknown";

report.generate({
  jsonDir: "./cucumber-report",
  reportPath: "./cucumber-report/html",
  pageTitle: "Expense Tracker – Test Report",
  reportName: "💸 Expense Tracker – Cucumber Report",
  metadata: {
    browser: { name: "chrome", version: BROWSER_VERSION },
    device: "Desktop",
    platform: { name: "Windows", version: "10" },
  },
  customData: {
    title: "Run Info",
    data: [
      { label: "Project", value: "Expense Tracker" },
      { label: "Author", value: "Anar Rustamov" },
      { label: "Execution Date", value: new Date().toLocaleDateString() },
    ],
  },
});

