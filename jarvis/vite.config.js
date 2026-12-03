import { Readable } from "node:stream";
import { fileURLToPath } from "node:url";
import { defineConfig, loadEnv } from "vite";
import { answer } from "./netlify/functions/ask.mjs";

export default defineConfig(({ mode }) => {
  const parent = fileURLToPath(new URL("../", import.meta.url));
  const root = fileURLToPath(new URL(".", import.meta.url));
  const prefixes = ["GOOGLE_API_KEY", "GEMINI_MODEL"];
  const settings = { ...loadEnv(mode, parent, prefixes), ...loadEnv(mode, root, prefixes) };
  return {
    plugins: [{
      name: "jarvis-local-api",
      configureServer(server) {
        server.middlewares.use("/api/ask", async (req, res) => {
          const request = new Request("http://localhost/api/ask", {
            method: req.method,
            ...(req.method === "POST" && { body: Readable.toWeb(req), duplex: "half" }),
          });
          const result = await answer(request, settings);
          res.writeHead(result.status, Object.fromEntries(result.headers));
          res.end(await result.text());
        });
      },
    }],
  };
});
