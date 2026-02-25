import type { Reporter, TestCase, TestResult } from "@playwright/test/reporter";
import * as fs from "fs";
import * as path from "path";

function getChromiumVersion(): string {
  try {
    const jsonPath = path.resolve(
      __dirname,
      "../node_modules/playwright-core/browsers.json"
    );
    const browsersJson = JSON.parse(fs.readFileSync(jsonPath, "utf-8")) as {
      browsers: Array<{ name: string; browserVersion: string }>;
    };
    const chromium = browsersJson.browsers.find((b) => b.name === "chromium");
    return chromium?.browserVersion ?? "unknown";
  } catch {
    return "unknown";
  }
}

const BROWSER_VERSION = getChromiumVersion();

interface CucumberStep {
  name: string;
  keyword: string;
  result: {
    status: string;
    duration: number;
    error_message?: string;
  };
  line: number;
}

interface CucumberElement {
  id: string;
  name: string;
  description: string;
  line: number;
  keyword: string;
  type: string;
  steps: CucumberStep[];
  tags: Array<{ name: string; line: number }>;
}

interface CucumberFeature {
  id: string;
  name: string;
  description: string;
  line: number;
  keyword: string;
  uri: string;
  elements: CucumberElement[];
  tags: Array<{ name: string; line: number }>;
  metadata: {
    browser: { name: string; version: string };
    device: string;
    platform: { name: string; version: string };
  };
}

class CucumberReporter implements Reporter {
  private features = new Map<string, CucumberFeature>();
  private outputDir: string;

  constructor(options: { outputDir?: string } = {}) {
    this.outputDir = options.outputDir ?? "cucumber-report";
  }

  onTestEnd(test: TestCase, result: TestResult): void {
    const filePath = test.location.file;
    const fileName = path.basename(filePath, ".spec.ts");

    // "add-expense" → "Add Expense"
    const featureName = fileName
      .split("-")
      .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
      .join(" ");

    if (!this.features.has(fileName)) {
      this.features.set(fileName, {
        id: fileName,
        name: featureName,
        description: "",
        line: 1,
        keyword: "Feature",
        uri: filePath.replace(/\\/g, "/"),
        elements: [],
        tags: [],
        metadata: {
          browser: { name: "chrome", version: BROWSER_VERSION },
          device: "Desktop",
          platform: { name: "Windows", version: "10" },
        },
      });
    }

    const feature = this.features.get(fileName)!;

    const status =
      result.status === "passed"
        ? "passed"
        : result.status === "skipped" || result.status === "interrupted"
        ? "skipped"
        : "failed";

    const step: CucumberStep = {
      name: test.title,
      keyword: "When ",
      result: {
        status,
        duration: result.duration * 1_000_000, // ms → nanoseconds
      },
      line: test.location.line,
    };

    if (status === "failed" && result.errors.length > 0) {
      step.result.error_message = result.errors
        .map((e) => e.message ?? String(e))
        .join("\n");
    }

    const scenarioId = `${fileName};${test.title
      .toLowerCase()
      .replace(/\s+/g, "-")
      .replace(/[^a-z0-9-]/g, "")}`;

    feature.elements.push({
      id: scenarioId,
      name: test.title,
      description: "",
      line: test.location.line,
      keyword: "Scenario",
      type: "scenario",
      steps: [step],
      tags: [],
    });
  }

  onEnd(): void {
    const json = JSON.stringify(Array.from(this.features.values()), null, 2);
    fs.mkdirSync(this.outputDir, { recursive: true });
    const outFile = path.join(this.outputDir, "results.json");
    fs.writeFileSync(outFile, json, "utf-8");
    console.log(`\n✅ Cucumber JSON → ${outFile}`);
  }
}

export default CucumberReporter;

