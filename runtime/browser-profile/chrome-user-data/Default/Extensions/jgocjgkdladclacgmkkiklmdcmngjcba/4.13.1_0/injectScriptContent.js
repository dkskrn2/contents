const e = document.createElement("script");
e.src = chrome.runtime.getURL("/injectScript.js");
e.type = "module";
e.onload = () => e.remove();
(document.head || document.documentElement).append(e);
