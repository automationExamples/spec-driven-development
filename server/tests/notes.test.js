const request = require("supertest");
const { createApp } = require("../src/app");

describe("App bootstrap", () => {
  it("responds to health check", async () => {
    const app = createApp();
    const res = await request(app).get("/health");

    expect(res.status).toBe(200);
    expect(res.body).toEqual({ ok: true });
  });
});
