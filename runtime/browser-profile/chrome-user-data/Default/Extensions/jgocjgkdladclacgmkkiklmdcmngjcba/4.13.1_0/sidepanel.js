window.matchMedia("(prefers-color-scheme: dark)").matches && document.body.classList.add("dark");
document.addEventListener("DOMContentLoaded", async () => {
  var _a;
  try {
    const t = (_a = (await chrome.tabs.query({ active: true, currentWindow: true })).at(0)) == null ? void 0 : _a.id;
    if (!t)
      return;
    n(t), t && await chrome.runtime.connect({ name: `sidepanel-${t}` }), window.addEventListener("message", (a) => {
      try {
        return a.origin !== "https://app.gpt.space" ? void 0 : (console.log("\u{1F4E7} message from webApp:", t, a.data), chrome.tabs.sendMessage(t, { data: a.data }));
      } catch (o) {
        console.error(`\u274C Error while relaying message from webApp to content.ts 
\u25B6\uFE0F Details: ${JSON.stringify(o)}`);
      }
    });
  } catch (r) {
    console.error(`\u274C Error while setting initTab 
\u25B6\uFE0F Details: ${JSON.stringify(r)}`);
  }
  const e = document.createElement("iframe");
  e.style.cssText = "box-sizing: border-box; height: 100%; width: 100%; z-index: 1000; background-color: white; border: none;", e.allow = "clipboard-read; clipboard-write; payment", e.loading = "lazy", e.id = "gptw", e.src = "https://app.gpt.space", e.name = "chromeExt", document.body.appendChild(e);
});
const n = (e) => chrome.runtime.onMessage.addListener(async (r) => {
  var _a;
  try {
    const t = document.getElementById("gptw");
    e === r.tabId && ((_a = t.contentWindow) == null ? void 0 : _a.postMessage(r, "*"));
  } catch {
    console.error("\u274C Error while relaying message from content.ts to webApp");
  }
});
