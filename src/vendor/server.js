// Mock verification vendor. Fails the first call for each name to exercise retries.
const http = require("http");
const seen = new Set();
http.createServer((req, res) => {
  const name = new URL(req.url, "http://x").searchParams.get("name") || "";
  if (!seen.has(name)) { seen.add(name); res.writeHead(503); return res.end(); }
  res.writeHead(200, { "Content-Type": "application/json" });
  res.end(JSON.stringify({ match: /blocked/i.test(name) }));
}).listen(process.env.PORT || 4000);
