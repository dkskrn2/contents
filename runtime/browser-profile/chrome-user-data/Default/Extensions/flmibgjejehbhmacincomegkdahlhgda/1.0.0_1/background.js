var Rn = Object.defineProperty;
var vn = (s, n, a) => n in s ? Rn(s, n, { enumerable: !0, configurable: !0, writable: !0, value: a }) : s[n] = a;
var z = (s, n, a) => vn(s, typeof n != "symbol" ? n + "" : n, a);
var oe = typeof globalThis < "u" ? globalThis : typeof window < "u" ? window : typeof global < "u" ? global : typeof self < "u" ? self : {};
function wr(s) {
  return s && s.__esModule && Object.prototype.hasOwnProperty.call(s, "default") ? s.default : s;
}
var yr = { exports: {} }, On = yr.exports, rt;
function In() {
  return rt || (rt = 1, (function(s, n) {
    (function(a, u) {
      u(s);
    })(typeof globalThis < "u" ? globalThis : typeof self < "u" ? self : On, function(a) {
      if (!(globalThis.chrome && globalThis.chrome.runtime && globalThis.chrome.runtime.id))
        throw new Error("This script should only be loaded in a browser extension.");
      if (globalThis.browser && globalThis.browser.runtime && globalThis.browser.runtime.id)
        a.exports = globalThis.browser;
      else {
        const u = "The message port closed before a response was received.", d = (b) => {
          const x = {
            alarms: {
              clear: {
                minArgs: 0,
                maxArgs: 1
              },
              clearAll: {
                minArgs: 0,
                maxArgs: 0
              },
              get: {
                minArgs: 0,
                maxArgs: 1
              },
              getAll: {
                minArgs: 0,
                maxArgs: 0
              }
            },
            bookmarks: {
              create: {
                minArgs: 1,
                maxArgs: 1
              },
              get: {
                minArgs: 1,
                maxArgs: 1
              },
              getChildren: {
                minArgs: 1,
                maxArgs: 1
              },
              getRecent: {
                minArgs: 1,
                maxArgs: 1
              },
              getSubTree: {
                minArgs: 1,
                maxArgs: 1
              },
              getTree: {
                minArgs: 0,
                maxArgs: 0
              },
              move: {
                minArgs: 2,
                maxArgs: 2
              },
              remove: {
                minArgs: 1,
                maxArgs: 1
              },
              removeTree: {
                minArgs: 1,
                maxArgs: 1
              },
              search: {
                minArgs: 1,
                maxArgs: 1
              },
              update: {
                minArgs: 2,
                maxArgs: 2
              }
            },
            browserAction: {
              disable: {
                minArgs: 0,
                maxArgs: 1,
                fallbackToNoCallback: !0
              },
              enable: {
                minArgs: 0,
                maxArgs: 1,
                fallbackToNoCallback: !0
              },
              getBadgeBackgroundColor: {
                minArgs: 1,
                maxArgs: 1
              },
              getBadgeText: {
                minArgs: 1,
                maxArgs: 1
              },
              getPopup: {
                minArgs: 1,
                maxArgs: 1
              },
              getTitle: {
                minArgs: 1,
                maxArgs: 1
              },
              openPopup: {
                minArgs: 0,
                maxArgs: 0
              },
              setBadgeBackgroundColor: {
                minArgs: 1,
                maxArgs: 1,
                fallbackToNoCallback: !0
              },
              setBadgeText: {
                minArgs: 1,
                maxArgs: 1,
                fallbackToNoCallback: !0
              },
              setIcon: {
                minArgs: 1,
                maxArgs: 1
              },
              setPopup: {
                minArgs: 1,
                maxArgs: 1,
                fallbackToNoCallback: !0
              },
              setTitle: {
                minArgs: 1,
                maxArgs: 1,
                fallbackToNoCallback: !0
              }
            },
            browsingData: {
              remove: {
                minArgs: 2,
                maxArgs: 2
              },
              removeCache: {
                minArgs: 1,
                maxArgs: 1
              },
              removeCookies: {
                minArgs: 1,
                maxArgs: 1
              },
              removeDownloads: {
                minArgs: 1,
                maxArgs: 1
              },
              removeFormData: {
                minArgs: 1,
                maxArgs: 1
              },
              removeHistory: {
                minArgs: 1,
                maxArgs: 1
              },
              removeLocalStorage: {
                minArgs: 1,
                maxArgs: 1
              },
              removePasswords: {
                minArgs: 1,
                maxArgs: 1
              },
              removePluginData: {
                minArgs: 1,
                maxArgs: 1
              },
              settings: {
                minArgs: 0,
                maxArgs: 0
              }
            },
            commands: {
              getAll: {
                minArgs: 0,
                maxArgs: 0
              }
            },
            contextMenus: {
              remove: {
                minArgs: 1,
                maxArgs: 1
              },
              removeAll: {
                minArgs: 0,
                maxArgs: 0
              },
              update: {
                minArgs: 2,
                maxArgs: 2
              }
            },
            cookies: {
              get: {
                minArgs: 1,
                maxArgs: 1
              },
              getAll: {
                minArgs: 1,
                maxArgs: 1
              },
              getAllCookieStores: {
                minArgs: 0,
                maxArgs: 0
              },
              remove: {
                minArgs: 1,
                maxArgs: 1
              },
              set: {
                minArgs: 1,
                maxArgs: 1
              }
            },
            devtools: {
              inspectedWindow: {
                eval: {
                  minArgs: 1,
                  maxArgs: 2,
                  singleCallbackArg: !1
                }
              },
              panels: {
                create: {
                  minArgs: 3,
                  maxArgs: 3,
                  singleCallbackArg: !0
                },
                elements: {
                  createSidebarPane: {
                    minArgs: 1,
                    maxArgs: 1
                  }
                }
              }
            },
            downloads: {
              cancel: {
                minArgs: 1,
                maxArgs: 1
              },
              download: {
                minArgs: 1,
                maxArgs: 1
              },
              erase: {
                minArgs: 1,
                maxArgs: 1
              },
              getFileIcon: {
                minArgs: 1,
                maxArgs: 2
              },
              open: {
                minArgs: 1,
                maxArgs: 1,
                fallbackToNoCallback: !0
              },
              pause: {
                minArgs: 1,
                maxArgs: 1
              },
              removeFile: {
                minArgs: 1,
                maxArgs: 1
              },
              resume: {
                minArgs: 1,
                maxArgs: 1
              },
              search: {
                minArgs: 1,
                maxArgs: 1
              },
              show: {
                minArgs: 1,
                maxArgs: 1,
                fallbackToNoCallback: !0
              }
            },
            extension: {
              isAllowedFileSchemeAccess: {
                minArgs: 0,
                maxArgs: 0
              },
              isAllowedIncognitoAccess: {
                minArgs: 0,
                maxArgs: 0
              }
            },
            history: {
              addUrl: {
                minArgs: 1,
                maxArgs: 1
              },
              deleteAll: {
                minArgs: 0,
                maxArgs: 0
              },
              deleteRange: {
                minArgs: 1,
                maxArgs: 1
              },
              deleteUrl: {
                minArgs: 1,
                maxArgs: 1
              },
              getVisits: {
                minArgs: 1,
                maxArgs: 1
              },
              search: {
                minArgs: 1,
                maxArgs: 1
              }
            },
            i18n: {
              detectLanguage: {
                minArgs: 1,
                maxArgs: 1
              },
              getAcceptLanguages: {
                minArgs: 0,
                maxArgs: 0
              }
            },
            identity: {
              launchWebAuthFlow: {
                minArgs: 1,
                maxArgs: 1
              }
            },
            idle: {
              queryState: {
                minArgs: 1,
                maxArgs: 1
              }
            },
            management: {
              get: {
                minArgs: 1,
                maxArgs: 1
              },
              getAll: {
                minArgs: 0,
                maxArgs: 0
              },
              getSelf: {
                minArgs: 0,
                maxArgs: 0
              },
              setEnabled: {
                minArgs: 2,
                maxArgs: 2
              },
              uninstallSelf: {
                minArgs: 0,
                maxArgs: 1
              }
            },
            notifications: {
              clear: {
                minArgs: 1,
                maxArgs: 1
              },
              create: {
                minArgs: 1,
                maxArgs: 2
              },
              getAll: {
                minArgs: 0,
                maxArgs: 0
              },
              getPermissionLevel: {
                minArgs: 0,
                maxArgs: 0
              },
              update: {
                minArgs: 2,
                maxArgs: 2
              }
            },
            pageAction: {
              getPopup: {
                minArgs: 1,
                maxArgs: 1
              },
              getTitle: {
                minArgs: 1,
                maxArgs: 1
              },
              hide: {
                minArgs: 1,
                maxArgs: 1,
                fallbackToNoCallback: !0
              },
              setIcon: {
                minArgs: 1,
                maxArgs: 1
              },
              setPopup: {
                minArgs: 1,
                maxArgs: 1,
                fallbackToNoCallback: !0
              },
              setTitle: {
                minArgs: 1,
                maxArgs: 1,
                fallbackToNoCallback: !0
              },
              show: {
                minArgs: 1,
                maxArgs: 1,
                fallbackToNoCallback: !0
              }
            },
            permissions: {
              contains: {
                minArgs: 1,
                maxArgs: 1
              },
              getAll: {
                minArgs: 0,
                maxArgs: 0
              },
              remove: {
                minArgs: 1,
                maxArgs: 1
              },
              request: {
                minArgs: 1,
                maxArgs: 1
              }
            },
            runtime: {
              getBackgroundPage: {
                minArgs: 0,
                maxArgs: 0
              },
              getPlatformInfo: {
                minArgs: 0,
                maxArgs: 0
              },
              openOptionsPage: {
                minArgs: 0,
                maxArgs: 0
              },
              requestUpdateCheck: {
                minArgs: 0,
                maxArgs: 0
              },
              sendMessage: {
                minArgs: 1,
                maxArgs: 3
              },
              sendNativeMessage: {
                minArgs: 2,
                maxArgs: 2
              },
              setUninstallURL: {
                minArgs: 1,
                maxArgs: 1
              }
            },
            sessions: {
              getDevices: {
                minArgs: 0,
                maxArgs: 1
              },
              getRecentlyClosed: {
                minArgs: 0,
                maxArgs: 1
              },
              restore: {
                minArgs: 0,
                maxArgs: 1
              }
            },
            storage: {
              local: {
                clear: {
                  minArgs: 0,
                  maxArgs: 0
                },
                get: {
                  minArgs: 0,
                  maxArgs: 1
                },
                getBytesInUse: {
                  minArgs: 0,
                  maxArgs: 1
                },
                remove: {
                  minArgs: 1,
                  maxArgs: 1
                },
                set: {
                  minArgs: 1,
                  maxArgs: 1
                }
              },
              managed: {
                get: {
                  minArgs: 0,
                  maxArgs: 1
                },
                getBytesInUse: {
                  minArgs: 0,
                  maxArgs: 1
                }
              },
              sync: {
                clear: {
                  minArgs: 0,
                  maxArgs: 0
                },
                get: {
                  minArgs: 0,
                  maxArgs: 1
                },
                getBytesInUse: {
                  minArgs: 0,
                  maxArgs: 1
                },
                remove: {
                  minArgs: 1,
                  maxArgs: 1
                },
                set: {
                  minArgs: 1,
                  maxArgs: 1
                }
              }
            },
            tabs: {
              captureVisibleTab: {
                minArgs: 0,
                maxArgs: 2
              },
              create: {
                minArgs: 1,
                maxArgs: 1
              },
              detectLanguage: {
                minArgs: 0,
                maxArgs: 1
              },
              discard: {
                minArgs: 0,
                maxArgs: 1
              },
              duplicate: {
                minArgs: 1,
                maxArgs: 1
              },
              executeScript: {
                minArgs: 1,
                maxArgs: 2
              },
              get: {
                minArgs: 1,
                maxArgs: 1
              },
              getCurrent: {
                minArgs: 0,
                maxArgs: 0
              },
              getZoom: {
                minArgs: 0,
                maxArgs: 1
              },
              getZoomSettings: {
                minArgs: 0,
                maxArgs: 1
              },
              goBack: {
                minArgs: 0,
                maxArgs: 1
              },
              goForward: {
                minArgs: 0,
                maxArgs: 1
              },
              highlight: {
                minArgs: 1,
                maxArgs: 1
              },
              insertCSS: {
                minArgs: 1,
                maxArgs: 2
              },
              move: {
                minArgs: 2,
                maxArgs: 2
              },
              query: {
                minArgs: 1,
                maxArgs: 1
              },
              reload: {
                minArgs: 0,
                maxArgs: 2
              },
              remove: {
                minArgs: 1,
                maxArgs: 1
              },
              removeCSS: {
                minArgs: 1,
                maxArgs: 2
              },
              sendMessage: {
                minArgs: 2,
                maxArgs: 3
              },
              setZoom: {
                minArgs: 1,
                maxArgs: 2
              },
              setZoomSettings: {
                minArgs: 1,
                maxArgs: 2
              },
              update: {
                minArgs: 1,
                maxArgs: 2
              }
            },
            topSites: {
              get: {
                minArgs: 0,
                maxArgs: 0
              }
            },
            webNavigation: {
              getAllFrames: {
                minArgs: 1,
                maxArgs: 1
              },
              getFrame: {
                minArgs: 1,
                maxArgs: 1
              }
            },
            webRequest: {
              handlerBehaviorChanged: {
                minArgs: 0,
                maxArgs: 0
              }
            },
            windows: {
              create: {
                minArgs: 0,
                maxArgs: 1
              },
              get: {
                minArgs: 1,
                maxArgs: 2
              },
              getAll: {
                minArgs: 0,
                maxArgs: 1
              },
              getCurrent: {
                minArgs: 0,
                maxArgs: 1
              },
              getLastFocused: {
                minArgs: 0,
                maxArgs: 1
              },
              remove: {
                minArgs: 1,
                maxArgs: 1
              },
              update: {
                minArgs: 2,
                maxArgs: 2
              }
            }
          };
          if (Object.keys(x).length === 0)
            throw new Error("api-metadata.json has not been included in browser-polyfill");
          class R extends WeakMap {
            constructor(l, y = void 0) {
              super(y), this.createItem = l;
            }
            get(l) {
              return this.has(l) || this.set(l, this.createItem(l)), super.get(l);
            }
          }
          const U = (c) => c && typeof c == "object" && typeof c.then == "function", T = (c, l) => (...y) => {
            b.runtime.lastError ? c.reject(new Error(b.runtime.lastError.message)) : l.singleCallbackArg || y.length <= 1 && l.singleCallbackArg !== !1 ? c.resolve(y[0]) : c.resolve(y);
          }, p = (c) => c == 1 ? "argument" : "arguments", D = (c, l) => function(S, ...v) {
            if (v.length < l.minArgs)
              throw new Error(`Expected at least ${l.minArgs} ${p(l.minArgs)} for ${c}(), got ${v.length}`);
            if (v.length > l.maxArgs)
              throw new Error(`Expected at most ${l.maxArgs} ${p(l.maxArgs)} for ${c}(), got ${v.length}`);
            return new Promise((O, P) => {
              if (l.fallbackToNoCallback)
                try {
                  S[c](...v, T({
                    resolve: O,
                    reject: P
                  }, l));
                } catch (A) {
                  console.warn(`${c} API method doesn't seem to support the callback parameter, falling back to call it without a callback: `, A), S[c](...v), l.fallbackToNoCallback = !1, l.noCallback = !0, O();
                }
              else l.noCallback ? (S[c](...v), O()) : S[c](...v, T({
                resolve: O,
                reject: P
              }, l));
            });
          }, L = (c, l, y) => new Proxy(l, {
            apply(S, v, O) {
              return y.call(v, c, ...O);
            }
          });
          let G = Function.call.bind(Object.prototype.hasOwnProperty);
          const j = (c, l = {}, y = {}) => {
            let S = /* @__PURE__ */ Object.create(null), v = {
              has(P, A) {
                return A in c || A in S;
              },
              get(P, A, B) {
                if (A in S)
                  return S[A];
                if (!(A in c))
                  return;
                let I = c[A];
                if (typeof I == "function")
                  if (typeof l[A] == "function")
                    I = L(c, c[A], l[A]);
                  else if (G(y, A)) {
                    let Y = D(A, y[A]);
                    I = L(c, c[A], Y);
                  } else
                    I = I.bind(c);
                else if (typeof I == "object" && I !== null && (G(l, A) || G(y, A)))
                  I = j(I, l[A], y[A]);
                else if (G(y, "*"))
                  I = j(I, l[A], y["*"]);
                else
                  return Object.defineProperty(S, A, {
                    configurable: !0,
                    enumerable: !0,
                    get() {
                      return c[A];
                    },
                    set(Y) {
                      c[A] = Y;
                    }
                  }), I;
                return S[A] = I, I;
              },
              set(P, A, B, I) {
                return A in S ? S[A] = B : c[A] = B, !0;
              },
              defineProperty(P, A, B) {
                return Reflect.defineProperty(S, A, B);
              },
              deleteProperty(P, A) {
                return Reflect.deleteProperty(S, A);
              }
            }, O = Object.create(c);
            return new Proxy(O, v);
          }, $ = (c) => ({
            addListener(l, y, ...S) {
              l.addListener(c.get(y), ...S);
            },
            hasListener(l, y) {
              return l.hasListener(c.get(y));
            },
            removeListener(l, y) {
              l.removeListener(c.get(y));
            }
          }), te = new R((c) => typeof c != "function" ? c : function(y) {
            const S = j(y, {}, {
              getContent: {
                minArgs: 0,
                maxArgs: 0
              }
            });
            c(S);
          }), F = new R((c) => typeof c != "function" ? c : function(y, S, v) {
            let O = !1, P, A = new Promise((ee) => {
              P = function(q) {
                O = !0, ee(q);
              };
            }), B;
            try {
              B = c(y, S, P);
            } catch (ee) {
              B = Promise.reject(ee);
            }
            const I = B !== !0 && U(B);
            if (B !== !0 && !I && !O)
              return !1;
            const Y = (ee) => {
              ee.then((q) => {
                v(q);
              }, (q) => {
                let fe;
                q && (q instanceof Error || typeof q.message == "string") ? fe = q.message : fe = "An unexpected error occurred", v({
                  __mozWebExtensionPolyfillReject__: !0,
                  message: fe
                });
              }).catch((q) => {
                console.error("Failed to send onMessage rejected reply", q);
              });
            };
            return Y(I ? B : A), !0;
          }), w = ({
            reject: c,
            resolve: l
          }, y) => {
            b.runtime.lastError ? b.runtime.lastError.message === u ? l() : c(new Error(b.runtime.lastError.message)) : y && y.__mozWebExtensionPolyfillReject__ ? c(new Error(y.message)) : l(y);
          }, Z = (c, l, y, ...S) => {
            if (S.length < l.minArgs)
              throw new Error(`Expected at least ${l.minArgs} ${p(l.minArgs)} for ${c}(), got ${S.length}`);
            if (S.length > l.maxArgs)
              throw new Error(`Expected at most ${l.maxArgs} ${p(l.maxArgs)} for ${c}(), got ${S.length}`);
            return new Promise((v, O) => {
              const P = w.bind(null, {
                resolve: v,
                reject: O
              });
              S.push(P), y.sendMessage(...S);
            });
          }, ue = {
            devtools: {
              network: {
                onRequestFinished: $(te)
              }
            },
            runtime: {
              onMessage: $(F),
              onMessageExternal: $(F),
              sendMessage: Z.bind(null, "sendMessage", {
                minArgs: 1,
                maxArgs: 3
              })
            },
            tabs: {
              sendMessage: Z.bind(null, "sendMessage", {
                minArgs: 2,
                maxArgs: 3
              })
            }
          }, ne = {
            clear: {
              minArgs: 1,
              maxArgs: 1
            },
            get: {
              minArgs: 1,
              maxArgs: 1
            },
            set: {
              minArgs: 1,
              maxArgs: 1
            }
          };
          return x.privacy = {
            network: {
              "*": ne
            },
            services: {
              "*": ne
            },
            websites: {
              "*": ne
            }
          }, j(b, ue, x);
        };
        a.exports = d(chrome);
      }
    });
  })(yr)), yr.exports;
}
In();
const xt = {
  SIGN_IN: "/browser-extension-signup"
}, _r = {
  ENHANCE_PROMPT: "/v2/enhance-prompt-extension",
  REFRESH_ACCESS_TOKEN: "/v1/refresh-token",
  GET_USER_INFO: "/v1/user"
};
var Mr, tt;
function Pn() {
  if (tt) return Mr;
  tt = 1;
  var s = "[object Symbol]", n = /[^\x00-\x2f\x3a-\x40\x5b-\x60\x7b-\x7f]+/g, a = /[\xc0-\xd6\xd8-\xf6\xf8-\xff\u0100-\u017f]/g, u = "\\ud800-\\udfff", d = "\\u0300-\\u036f\\ufe20-\\ufe23", b = "\\u20d0-\\u20f0", x = "\\u2700-\\u27bf", R = "a-z\\xdf-\\xf6\\xf8-\\xff", U = "\\xac\\xb1\\xd7\\xf7", T = "\\x00-\\x2f\\x3a-\\x40\\x5b-\\x60\\x7b-\\xbf", p = "\\u2000-\\u206f", D = " \\t\\x0b\\f\\xa0\\ufeff\\n\\r\\u2028\\u2029\\u1680\\u180e\\u2000\\u2001\\u2002\\u2003\\u2004\\u2005\\u2006\\u2007\\u2008\\u2009\\u200a\\u202f\\u205f\\u3000", L = "A-Z\\xc0-\\xd6\\xd8-\\xde", G = "\\ufe0e\\ufe0f", j = U + T + p + D, $ = "['’]", te = "[" + u + "]", F = "[" + j + "]", w = "[" + d + b + "]", Z = "\\d+", ue = "[" + x + "]", ne = "[" + R + "]", c = "[^" + u + j + Z + x + R + L + "]", l = "\\ud83c[\\udffb-\\udfff]", y = "(?:" + w + "|" + l + ")", S = "[^" + u + "]", v = "(?:\\ud83c[\\udde6-\\uddff]){2}", O = "[\\ud800-\\udbff][\\udc00-\\udfff]", P = "[" + L + "]", A = "\\u200d", B = "(?:" + ne + "|" + c + ")", I = "(?:" + P + "|" + c + ")", Y = "(?:" + $ + "(?:d|ll|m|re|s|t|ve))?", ee = "(?:" + $ + "(?:D|LL|M|RE|S|T|VE))?", q = y + "?", fe = "[" + G + "]?", He = "(?:" + A + "(?:" + [S, v, O].join("|") + ")" + fe + q + ")*", Pe = fe + q + He, ze = "(?:" + [ue, v, O].join("|") + ")" + Pe, Ze = "(?:" + [S + w + "?", w, v, O, te].join("|") + ")", Ke = RegExp($, "g"), Je = RegExp(w, "g"), Ye = RegExp(l + "(?=" + l + ")|" + Ze + Pe, "g"), C = RegExp([
    P + "?" + ne + "+" + Y + "(?=" + [F, P, "$"].join("|") + ")",
    I + "+" + ee + "(?=" + [F, P + B, "$"].join("|") + ")",
    P + "?" + B + "+" + Y,
    P + "+" + ee,
    Z,
    ze
  ].join("|"), "g"), Le = RegExp("[" + A + u + d + b + G + "]"), Xe = /[a-z][A-Z]|[A-Z]{2,}[a-z]|[0-9][a-zA-Z]|[a-zA-Z][0-9]|[^a-zA-Z0-9 ]/, se = {
    // Latin-1 Supplement block.
    À: "A",
    Á: "A",
    Â: "A",
    Ã: "A",
    Ä: "A",
    Å: "A",
    à: "a",
    á: "a",
    â: "a",
    ã: "a",
    ä: "a",
    å: "a",
    Ç: "C",
    ç: "c",
    Ð: "D",
    ð: "d",
    È: "E",
    É: "E",
    Ê: "E",
    Ë: "E",
    è: "e",
    é: "e",
    ê: "e",
    ë: "e",
    Ì: "I",
    Í: "I",
    Î: "I",
    Ï: "I",
    ì: "i",
    í: "i",
    î: "i",
    ï: "i",
    Ñ: "N",
    ñ: "n",
    Ò: "O",
    Ó: "O",
    Ô: "O",
    Õ: "O",
    Ö: "O",
    Ø: "O",
    ò: "o",
    ó: "o",
    ô: "o",
    õ: "o",
    ö: "o",
    ø: "o",
    Ù: "U",
    Ú: "U",
    Û: "U",
    Ü: "U",
    ù: "u",
    ú: "u",
    û: "u",
    ü: "u",
    Ý: "Y",
    ý: "y",
    ÿ: "y",
    Æ: "Ae",
    æ: "ae",
    Þ: "Th",
    þ: "th",
    ß: "ss",
    // Latin Extended-A block.
    Ā: "A",
    Ă: "A",
    Ą: "A",
    ā: "a",
    ă: "a",
    ą: "a",
    Ć: "C",
    Ĉ: "C",
    Ċ: "C",
    Č: "C",
    ć: "c",
    ĉ: "c",
    ċ: "c",
    č: "c",
    Ď: "D",
    Đ: "D",
    ď: "d",
    đ: "d",
    Ē: "E",
    Ĕ: "E",
    Ė: "E",
    Ę: "E",
    Ě: "E",
    ē: "e",
    ĕ: "e",
    ė: "e",
    ę: "e",
    ě: "e",
    Ĝ: "G",
    Ğ: "G",
    Ġ: "G",
    Ģ: "G",
    ĝ: "g",
    ğ: "g",
    ġ: "g",
    ģ: "g",
    Ĥ: "H",
    Ħ: "H",
    ĥ: "h",
    ħ: "h",
    Ĩ: "I",
    Ī: "I",
    Ĭ: "I",
    Į: "I",
    İ: "I",
    ĩ: "i",
    ī: "i",
    ĭ: "i",
    į: "i",
    ı: "i",
    Ĵ: "J",
    ĵ: "j",
    Ķ: "K",
    ķ: "k",
    ĸ: "k",
    Ĺ: "L",
    Ļ: "L",
    Ľ: "L",
    Ŀ: "L",
    Ł: "L",
    ĺ: "l",
    ļ: "l",
    ľ: "l",
    ŀ: "l",
    ł: "l",
    Ń: "N",
    Ņ: "N",
    Ň: "N",
    Ŋ: "N",
    ń: "n",
    ņ: "n",
    ň: "n",
    ŋ: "n",
    Ō: "O",
    Ŏ: "O",
    Ő: "O",
    ō: "o",
    ŏ: "o",
    ő: "o",
    Ŕ: "R",
    Ŗ: "R",
    Ř: "R",
    ŕ: "r",
    ŗ: "r",
    ř: "r",
    Ś: "S",
    Ŝ: "S",
    Ş: "S",
    Š: "S",
    ś: "s",
    ŝ: "s",
    ş: "s",
    š: "s",
    Ţ: "T",
    Ť: "T",
    Ŧ: "T",
    ţ: "t",
    ť: "t",
    ŧ: "t",
    Ũ: "U",
    Ū: "U",
    Ŭ: "U",
    Ů: "U",
    Ű: "U",
    Ų: "U",
    ũ: "u",
    ū: "u",
    ŭ: "u",
    ů: "u",
    ű: "u",
    ų: "u",
    Ŵ: "W",
    ŵ: "w",
    Ŷ: "Y",
    ŷ: "y",
    Ÿ: "Y",
    Ź: "Z",
    Ż: "Z",
    Ž: "Z",
    ź: "z",
    ż: "z",
    ž: "z",
    Ĳ: "IJ",
    ĳ: "ij",
    Œ: "Oe",
    œ: "oe",
    ŉ: "'n",
    ſ: "ss"
  }, Ne = typeof oe == "object" && oe && oe.Object === Object && oe, Ue = typeof self == "object" && self && self.Object === Object && self, Qe = Ne || Ue || Function("return this")();
  function Me(o, h, E, re) {
    for (var W = -1, be = o ? o.length : 0; ++W < be; )
      E = h(E, o[W], W, o);
    return E;
  }
  function ke(o) {
    return o.split("");
  }
  function De(o) {
    return o.match(n) || [];
  }
  function Ve(o) {
    return function(h) {
      return o == null ? void 0 : o[h];
    };
  }
  var je = Ve(se);
  function _e(o) {
    return Le.test(o);
  }
  function Ge(o) {
    return Xe.test(o);
  }
  function er(o) {
    return _e(o) ? rr(o) : ke(o);
  }
  function rr(o) {
    return o.match(Ye) || [];
  }
  function we(o) {
    return o.match(C) || [];
  }
  var tr = Object.prototype, Te = tr.toString, Be = Qe.Symbol, $e = Be ? Be.prototype : void 0, Fe = $e ? $e.toString : void 0;
  function f(o, h, E) {
    var re = -1, W = o.length;
    h < 0 && (h = -h > W ? 0 : W + h), E = E > W ? W : E, E < 0 && (E += W), W = h > E ? 0 : E - h >>> 0, h >>>= 0;
    for (var be = Array(W); ++re < W; )
      be[re] = o[re + h];
    return be;
  }
  function M(o) {
    if (typeof o == "string")
      return o;
    if (Tr(o))
      return Fe ? Fe.call(o) : "";
    var h = o + "";
    return h == "0" && 1 / o == -1 / 0 ? "-0" : h;
  }
  function ce(o, h, E) {
    var re = o.length;
    return E = E === void 0 ? re : E, !h && E >= re ? o : f(o, h, E);
  }
  function nr(o) {
    return function(h) {
      h = Ee(h);
      var E = _e(h) ? er(h) : void 0, re = E ? E[0] : h.charAt(0), W = E ? ce(E, 1).join("") : h.slice(1);
      return re[o]() + W;
    };
  }
  function K(o) {
    return function(h) {
      return Me(vr(Cr(h).replace(Ke, "")), o, "");
    };
  }
  function de(o) {
    return !!o && typeof o == "object";
  }
  function Tr(o) {
    return typeof o == "symbol" || de(o) && Te.call(o) == s;
  }
  function Ee(o) {
    return o == null ? "" : M(o);
  }
  var ur = K(function(o, h, E) {
    return h = h.toLowerCase(), o + (E ? Er(h) : h);
  });
  function Er(o) {
    return Rr(Ee(o).toLowerCase());
  }
  function Cr(o) {
    return o = Ee(o), o && o.replace(a, je).replace(Je, "");
  }
  var Rr = nr("toUpperCase");
  function vr(o, h, E) {
    return o = Ee(o), h = h, h === void 0 ? Ge(o) ? we(o) : De(o) : o.match(h) || [];
  }
  return Mr = ur, Mr;
}
var Ln = Pn();
const Nn = /* @__PURE__ */ wr(Ln);
var kr, nt;
function Un() {
  if (nt) return kr;
  nt = 1;
  function s(n) {
    var a = typeof n;
    return !!n && (a == "object" || a == "function");
  }
  return kr = s, kr;
}
var Mn = Un();
const st = /* @__PURE__ */ wr(Mn);
var Dr, at;
function kn() {
  if (at) return Dr;
  at = 1;
  var s = "[object Symbol]", n = /[^\x00-\x2f\x3a-\x40\x5b-\x60\x7b-\x7f]+/g, a = /[\xc0-\xd6\xd8-\xf6\xf8-\xff\u0100-\u017f]/g, u = "\\ud800-\\udfff", d = "\\u0300-\\u036f\\ufe20-\\ufe23", b = "\\u20d0-\\u20f0", x = "\\u2700-\\u27bf", R = "a-z\\xdf-\\xf6\\xf8-\\xff", U = "\\xac\\xb1\\xd7\\xf7", T = "\\x00-\\x2f\\x3a-\\x40\\x5b-\\x60\\x7b-\\xbf", p = "\\u2000-\\u206f", D = " \\t\\x0b\\f\\xa0\\ufeff\\n\\r\\u2028\\u2029\\u1680\\u180e\\u2000\\u2001\\u2002\\u2003\\u2004\\u2005\\u2006\\u2007\\u2008\\u2009\\u200a\\u202f\\u205f\\u3000", L = "A-Z\\xc0-\\xd6\\xd8-\\xde", G = "\\ufe0e\\ufe0f", j = U + T + p + D, $ = "['’]", te = "[" + j + "]", F = "[" + d + b + "]", w = "\\d+", Z = "[" + x + "]", ue = "[" + R + "]", ne = "[^" + u + j + w + x + R + L + "]", c = "\\ud83c[\\udffb-\\udfff]", l = "(?:" + F + "|" + c + ")", y = "[^" + u + "]", S = "(?:\\ud83c[\\udde6-\\uddff]){2}", v = "[\\ud800-\\udbff][\\udc00-\\udfff]", O = "[" + L + "]", P = "\\u200d", A = "(?:" + ue + "|" + ne + ")", B = "(?:" + O + "|" + ne + ")", I = "(?:" + $ + "(?:d|ll|m|re|s|t|ve))?", Y = "(?:" + $ + "(?:D|LL|M|RE|S|T|VE))?", ee = l + "?", q = "[" + G + "]?", fe = "(?:" + P + "(?:" + [y, S, v].join("|") + ")" + q + ee + ")*", He = q + ee + fe, Pe = "(?:" + [Z, S, v].join("|") + ")" + He, ze = RegExp($, "g"), Ze = RegExp(F, "g"), Ke = RegExp([
    O + "?" + ue + "+" + I + "(?=" + [te, O, "$"].join("|") + ")",
    B + "+" + Y + "(?=" + [te, O + A, "$"].join("|") + ")",
    O + "?" + A + "+" + I,
    O + "+" + Y,
    w,
    Pe
  ].join("|"), "g"), Je = /[a-z][A-Z]|[A-Z]{2,}[a-z]|[0-9][a-zA-Z]|[a-zA-Z][0-9]|[^a-zA-Z0-9 ]/, Ye = {
    // Latin-1 Supplement block.
    À: "A",
    Á: "A",
    Â: "A",
    Ã: "A",
    Ä: "A",
    Å: "A",
    à: "a",
    á: "a",
    â: "a",
    ã: "a",
    ä: "a",
    å: "a",
    Ç: "C",
    ç: "c",
    Ð: "D",
    ð: "d",
    È: "E",
    É: "E",
    Ê: "E",
    Ë: "E",
    è: "e",
    é: "e",
    ê: "e",
    ë: "e",
    Ì: "I",
    Í: "I",
    Î: "I",
    Ï: "I",
    ì: "i",
    í: "i",
    î: "i",
    ï: "i",
    Ñ: "N",
    ñ: "n",
    Ò: "O",
    Ó: "O",
    Ô: "O",
    Õ: "O",
    Ö: "O",
    Ø: "O",
    ò: "o",
    ó: "o",
    ô: "o",
    õ: "o",
    ö: "o",
    ø: "o",
    Ù: "U",
    Ú: "U",
    Û: "U",
    Ü: "U",
    ù: "u",
    ú: "u",
    û: "u",
    ü: "u",
    Ý: "Y",
    ý: "y",
    ÿ: "y",
    Æ: "Ae",
    æ: "ae",
    Þ: "Th",
    þ: "th",
    ß: "ss",
    // Latin Extended-A block.
    Ā: "A",
    Ă: "A",
    Ą: "A",
    ā: "a",
    ă: "a",
    ą: "a",
    Ć: "C",
    Ĉ: "C",
    Ċ: "C",
    Č: "C",
    ć: "c",
    ĉ: "c",
    ċ: "c",
    č: "c",
    Ď: "D",
    Đ: "D",
    ď: "d",
    đ: "d",
    Ē: "E",
    Ĕ: "E",
    Ė: "E",
    Ę: "E",
    Ě: "E",
    ē: "e",
    ĕ: "e",
    ė: "e",
    ę: "e",
    ě: "e",
    Ĝ: "G",
    Ğ: "G",
    Ġ: "G",
    Ģ: "G",
    ĝ: "g",
    ğ: "g",
    ġ: "g",
    ģ: "g",
    Ĥ: "H",
    Ħ: "H",
    ĥ: "h",
    ħ: "h",
    Ĩ: "I",
    Ī: "I",
    Ĭ: "I",
    Į: "I",
    İ: "I",
    ĩ: "i",
    ī: "i",
    ĭ: "i",
    į: "i",
    ı: "i",
    Ĵ: "J",
    ĵ: "j",
    Ķ: "K",
    ķ: "k",
    ĸ: "k",
    Ĺ: "L",
    Ļ: "L",
    Ľ: "L",
    Ŀ: "L",
    Ł: "L",
    ĺ: "l",
    ļ: "l",
    ľ: "l",
    ŀ: "l",
    ł: "l",
    Ń: "N",
    Ņ: "N",
    Ň: "N",
    Ŋ: "N",
    ń: "n",
    ņ: "n",
    ň: "n",
    ŋ: "n",
    Ō: "O",
    Ŏ: "O",
    Ő: "O",
    ō: "o",
    ŏ: "o",
    ő: "o",
    Ŕ: "R",
    Ŗ: "R",
    Ř: "R",
    ŕ: "r",
    ŗ: "r",
    ř: "r",
    Ś: "S",
    Ŝ: "S",
    Ş: "S",
    Š: "S",
    ś: "s",
    ŝ: "s",
    ş: "s",
    š: "s",
    Ţ: "T",
    Ť: "T",
    Ŧ: "T",
    ţ: "t",
    ť: "t",
    ŧ: "t",
    Ũ: "U",
    Ū: "U",
    Ŭ: "U",
    Ů: "U",
    Ű: "U",
    Ų: "U",
    ũ: "u",
    ū: "u",
    ŭ: "u",
    ů: "u",
    ű: "u",
    ų: "u",
    Ŵ: "W",
    ŵ: "w",
    Ŷ: "Y",
    ŷ: "y",
    Ÿ: "Y",
    Ź: "Z",
    Ż: "Z",
    Ž: "Z",
    ź: "z",
    ż: "z",
    ž: "z",
    Ĳ: "IJ",
    ĳ: "ij",
    Œ: "Oe",
    œ: "oe",
    ŉ: "'n",
    ſ: "ss"
  }, C = typeof oe == "object" && oe && oe.Object === Object && oe, Le = typeof self == "object" && self && self.Object === Object && self, Xe = C || Le || Function("return this")();
  function se(f, M, ce, nr) {
    for (var K = -1, de = f ? f.length : 0; ++K < de; )
      ce = M(ce, f[K], K, f);
    return ce;
  }
  function Ne(f) {
    return f.match(n) || [];
  }
  function Ue(f) {
    return function(M) {
      return f == null ? void 0 : f[M];
    };
  }
  var Qe = Ue(Ye);
  function Me(f) {
    return Je.test(f);
  }
  function ke(f) {
    return f.match(Ke) || [];
  }
  var De = Object.prototype, Ve = De.toString, je = Xe.Symbol, _e = je ? je.prototype : void 0, Ge = _e ? _e.toString : void 0;
  function er(f) {
    if (typeof f == "string")
      return f;
    if (tr(f))
      return Ge ? Ge.call(f) : "";
    var M = f + "";
    return M == "0" && 1 / f == -1 / 0 ? "-0" : M;
  }
  function rr(f) {
    return function(M) {
      return se(Fe(Be(M).replace(ze, "")), f, "");
    };
  }
  function we(f) {
    return !!f && typeof f == "object";
  }
  function tr(f) {
    return typeof f == "symbol" || we(f) && Ve.call(f) == s;
  }
  function Te(f) {
    return f == null ? "" : er(f);
  }
  function Be(f) {
    return f = Te(f), f && f.replace(a, Qe).replace(Ze, "");
  }
  var $e = rr(function(f, M, ce) {
    return f + (ce ? "_" : "") + M.toLowerCase();
  });
  function Fe(f, M, ce) {
    return f = Te(f), M = M, M === void 0 ? Me(f) ? ke(f) : Ne(f) : f.match(M) || [];
  }
  return Dr = $e, Dr;
}
var Dn = kn();
const jn = /* @__PURE__ */ wr(Dn);
var ar = { exports: {} };
ar.exports;
var it;
function Gn() {
  return it || (it = 1, (function(s, n) {
    var a = 200, u = "Expected a function", d = "__lodash_hash_undefined__", b = 1, x = 2, R = 9007199254740991, U = "[object Arguments]", T = "[object Array]", p = "[object Boolean]", D = "[object Date]", L = "[object Error]", G = "[object Function]", j = "[object GeneratorFunction]", $ = "[object Map]", te = "[object Number]", F = "[object Object]", w = "[object Promise]", Z = "[object RegExp]", ue = "[object Set]", ne = "[object String]", c = "[object Symbol]", l = "[object WeakMap]", y = "[object ArrayBuffer]", S = "[object DataView]", v = "[object Float32Array]", O = "[object Float64Array]", P = "[object Int8Array]", A = "[object Int16Array]", B = "[object Int32Array]", I = "[object Uint8Array]", Y = "[object Uint8ClampedArray]", ee = "[object Uint16Array]", q = "[object Uint32Array]", fe = /\.|\[(?:[^[\]]*|(["'])(?:(?!\1)[^\\]|\\.)*?\1)\]/, He = /^\w*$/, Pe = /^\./, ze = /[^.[\]]+|\[(?:(-?\d+(?:\.\d+)?)|(["'])((?:(?!\2)[^\\]|\\.)*?)\2)\]|(?=(?:\.|\[\])(?:\.|\[\]|$))/g, Ze = /[\\^$.*+?()[\]{}|]/g, Ke = /\\(\\)?/g, Je = /^\[object .+?Constructor\]$/, Ye = /^(?:0|[1-9]\d*)$/, C = {};
    C[v] = C[O] = C[P] = C[A] = C[B] = C[I] = C[Y] = C[ee] = C[q] = !0, C[U] = C[T] = C[y] = C[p] = C[S] = C[D] = C[L] = C[G] = C[$] = C[te] = C[F] = C[Z] = C[ue] = C[ne] = C[l] = !1;
    var Le = typeof oe == "object" && oe && oe.Object === Object && oe, Xe = typeof self == "object" && self && self.Object === Object && self, se = Le || Xe || Function("return this")(), Ne = n && !n.nodeType && n, Ue = Ne && !0 && s && !s.nodeType && s, Qe = Ue && Ue.exports === Ne, Me = Qe && Le.process, ke = (function() {
      try {
        return Me && Me.binding("util");
      } catch {
      }
    })(), De = ke && ke.isTypedArray;
    function Ve(e, r) {
      for (var t = -1, i = e ? e.length : 0; ++t < i && r(e[t], t, e) !== !1; )
        ;
      return e;
    }
    function je(e, r) {
      for (var t = -1, i = e ? e.length : 0; ++t < i; )
        if (r(e[t], t, e))
          return !0;
      return !1;
    }
    function _e(e) {
      return function(r) {
        return r == null ? void 0 : r[e];
      };
    }
    function Ge(e, r) {
      for (var t = -1, i = Array(e); ++t < e; )
        i[t] = r(t);
      return i;
    }
    function er(e) {
      return function(r) {
        return e(r);
      };
    }
    function rr(e, r) {
      return e == null ? void 0 : e[r];
    }
    function we(e) {
      var r = !1;
      if (e != null && typeof e.toString != "function")
        try {
          r = !!(e + "");
        } catch {
        }
      return r;
    }
    function tr(e) {
      var r = -1, t = Array(e.size);
      return e.forEach(function(i, m) {
        t[++r] = [m, i];
      }), t;
    }
    function Te(e, r) {
      return function(t) {
        return e(r(t));
      };
    }
    function Be(e) {
      var r = -1, t = Array(e.size);
      return e.forEach(function(i) {
        t[++r] = i;
      }), t;
    }
    var $e = Array.prototype, Fe = Function.prototype, f = Object.prototype, M = se["__core-js_shared__"], ce = (function() {
      var e = /[^.]+$/.exec(M && M.keys && M.keys.IE_PROTO || "");
      return e ? "Symbol(src)_1." + e : "";
    })(), nr = Fe.toString, K = f.hasOwnProperty, de = f.toString, Tr = RegExp(
      "^" + nr.call(K).replace(Ze, "\\$&").replace(/hasOwnProperty|(function).*?(?=\\\()| for .+?(?=\\\])/g, "$1.*?") + "$"
    ), Ee = se.Symbol, ur = se.Uint8Array, Er = Te(Object.getPrototypeOf, Object), Cr = Object.create, Rr = f.propertyIsEnumerable, vr = $e.splice, o = Te(Object.keys, Object), h = qe(se, "DataView"), E = qe(se, "Map"), re = qe(se, "Promise"), W = qe(se, "Set"), be = qe(se, "WeakMap"), sr = qe(Object, "create"), St = Re(h), _t = Re(E), wt = Re(re), Tt = Re(W), Et = Re(be), cr = Ee ? Ee.prototype : void 0, Or = cr ? cr.valueOf : void 0, qr = cr ? cr.toString : void 0;
    function Ce(e) {
      var r = -1, t = e ? e.length : 0;
      for (this.clear(); ++r < t; ) {
        var i = e[r];
        this.set(i[0], i[1]);
      }
    }
    function Ct() {
      this.__data__ = sr ? sr(null) : {};
    }
    function Rt(e) {
      return this.has(e) && delete this.__data__[e];
    }
    function vt(e) {
      var r = this.__data__;
      if (sr) {
        var t = r[e];
        return t === d ? void 0 : t;
      }
      return K.call(r, e) ? r[e] : void 0;
    }
    function Ot(e) {
      var r = this.__data__;
      return sr ? r[e] !== void 0 : K.call(r, e);
    }
    function It(e, r) {
      var t = this.__data__;
      return t[e] = sr && r === void 0 ? d : r, this;
    }
    Ce.prototype.clear = Ct, Ce.prototype.delete = Rt, Ce.prototype.get = vt, Ce.prototype.has = Ot, Ce.prototype.set = It;
    function me(e) {
      var r = -1, t = e ? e.length : 0;
      for (this.clear(); ++r < t; ) {
        var i = e[r];
        this.set(i[0], i[1]);
      }
    }
    function Pt() {
      this.__data__ = [];
    }
    function Lt(e) {
      var r = this.__data__, t = gr(r, e);
      if (t < 0)
        return !1;
      var i = r.length - 1;
      return t == i ? r.pop() : vr.call(r, t, 1), !0;
    }
    function Nt(e) {
      var r = this.__data__, t = gr(r, e);
      return t < 0 ? void 0 : r[t][1];
    }
    function Ut(e) {
      return gr(this.__data__, e) > -1;
    }
    function Mt(e, r) {
      var t = this.__data__, i = gr(t, e);
      return i < 0 ? t.push([e, r]) : t[i][1] = r, this;
    }
    me.prototype.clear = Pt, me.prototype.delete = Lt, me.prototype.get = Nt, me.prototype.has = Ut, me.prototype.set = Mt;
    function Ae(e) {
      var r = -1, t = e ? e.length : 0;
      for (this.clear(); ++r < t; ) {
        var i = e[r];
        this.set(i[0], i[1]);
      }
    }
    function kt() {
      this.__data__ = {
        hash: new Ce(),
        map: new (E || me)(),
        string: new Ce()
      };
    }
    function Dt(e) {
      return fr(this, e).delete(e);
    }
    function jt(e) {
      return fr(this, e).get(e);
    }
    function Gt(e) {
      return fr(this, e).has(e);
    }
    function Bt(e, r) {
      return fr(this, e).set(e, r), this;
    }
    Ae.prototype.clear = kt, Ae.prototype.delete = Dt, Ae.prototype.get = jt, Ae.prototype.has = Gt, Ae.prototype.set = Bt;
    function lr(e) {
      var r = -1, t = e ? e.length : 0;
      for (this.__data__ = new Ae(); ++r < t; )
        this.add(e[r]);
    }
    function $t(e) {
      return this.__data__.set(e, d), this;
    }
    function Ft(e) {
      return this.__data__.has(e);
    }
    lr.prototype.add = lr.prototype.push = $t, lr.prototype.has = Ft;
    function xe(e) {
      this.__data__ = new me(e);
    }
    function qt() {
      this.__data__ = new me();
    }
    function Wt(e) {
      return this.__data__.delete(e);
    }
    function Ht(e) {
      return this.__data__.get(e);
    }
    function zt(e) {
      return this.__data__.has(e);
    }
    function Zt(e, r) {
      var t = this.__data__;
      if (t instanceof me) {
        var i = t.__data__;
        if (!E || i.length < a - 1)
          return i.push([e, r]), this;
        t = this.__data__ = new Ae(i);
      }
      return t.set(e, r), this;
    }
    xe.prototype.clear = qt, xe.prototype.delete = Wt, xe.prototype.get = Ht, xe.prototype.has = zt, xe.prototype.set = Zt;
    function Kt(e, r) {
      var t = he(e) || Xr(e) ? Ge(e.length, String) : [], i = t.length, m = !!i;
      for (var g in e)
        K.call(e, g) && !(m && (g == "length" || Zr(g, i))) && t.push(g);
      return t;
    }
    function gr(e, r) {
      for (var t = e.length; t--; )
        if (Yr(e[t][0], r))
          return t;
      return -1;
    }
    function Jt(e) {
      return We(e) ? Cr(e) : {};
    }
    var Yt = gn();
    function Xt(e, r) {
      return e && Yt(e, r, xr);
    }
    function Wr(e, r) {
      r = dr(r, e) ? [r] : Hr(r);
      for (var t = 0, i = r.length; e != null && t < i; )
        e = e[mr(r[t++])];
      return t && t == i ? e : void 0;
    }
    function Qt(e) {
      return de.call(e);
    }
    function Vt(e, r) {
      return e != null && r in Object(e);
    }
    function Ir(e, r, t, i, m) {
      return e === r ? !0 : e == null || r == null || !We(e) && !Ar(r) ? e !== e && r !== r : en(e, r, Ir, t, i, m);
    }
    function en(e, r, t, i, m, g) {
      var _ = he(e), k = he(r), N = T, H = T;
      _ || (N = ye(e), N = N == U ? F : N), k || (H = ye(r), H = H == U ? F : H);
      var X = N == F && !we(e), Q = H == F && !we(r), J = N == H;
      if (J && !X)
        return g || (g = new xe()), _ || Vr(e) ? zr(e, r, t, i, m, g) : fn(e, r, N, t, i, m, g);
      if (!(m & x)) {
        var ae = X && K.call(e, "__wrapped__"), ie = Q && K.call(r, "__wrapped__");
        if (ae || ie) {
          var Se = ae ? e.value() : e, pe = ie ? r.value() : r;
          return g || (g = new xe()), t(Se, pe, i, m, g);
        }
      }
      return J ? (g || (g = new xe()), dn(e, r, t, i, m, g)) : !1;
    }
    function rn(e, r, t, i) {
      var m = t.length, g = m;
      if (e == null)
        return !g;
      for (e = Object(e); m--; ) {
        var _ = t[m];
        if (_[2] ? _[1] !== e[_[0]] : !(_[0] in e))
          return !1;
      }
      for (; ++m < g; ) {
        _ = t[m];
        var k = _[0], N = e[k], H = _[1];
        if (_[2]) {
          if (N === void 0 && !(k in e))
            return !1;
        } else {
          var X = new xe(), Q;
          if (!(Q === void 0 ? Ir(H, N, i, b | x, X) : Q))
            return !1;
        }
      }
      return !0;
    }
    function tn(e) {
      if (!We(e) || hn(e))
        return !1;
      var r = Lr(e) || we(e) ? Tr : Je;
      return r.test(Re(e));
    }
    function nn(e) {
      return Ar(e) && Nr(e.length) && !!C[de.call(e)];
    }
    function sn(e) {
      return typeof e == "function" ? e : e == null ? En : typeof e == "object" ? he(e) ? un(e[0], e[1]) : on(e) : Cn(e);
    }
    function an(e) {
      if (!pn(e))
        return o(e);
      var r = [];
      for (var t in Object(e))
        K.call(e, t) && t != "constructor" && r.push(t);
      return r;
    }
    function on(e) {
      var r = mn(e);
      return r.length == 1 && r[0][2] ? Jr(r[0][0], r[0][1]) : function(t) {
        return t === e || rn(t, e, r);
      };
    }
    function un(e, r) {
      return dr(e) && Kr(r) ? Jr(mr(e), r) : function(t) {
        var i = _n(t, e);
        return i === void 0 && i === r ? wn(t, e) : Ir(r, i, void 0, b | x);
      };
    }
    function cn(e) {
      return function(r) {
        return Wr(r, e);
      };
    }
    function ln(e) {
      if (typeof e == "string")
        return e;
      if (Ur(e))
        return qr ? qr.call(e) : "";
      var r = e + "";
      return r == "0" && 1 / e == -1 / 0 ? "-0" : r;
    }
    function Hr(e) {
      return he(e) ? e : bn(e);
    }
    function gn(e) {
      return function(r, t, i) {
        for (var m = -1, g = Object(r), _ = i(r), k = _.length; k--; ) {
          var N = _[++m];
          if (t(g[N], N, g) === !1)
            break;
        }
        return r;
      };
    }
    function zr(e, r, t, i, m, g) {
      var _ = m & x, k = e.length, N = r.length;
      if (k != N && !(_ && N > k))
        return !1;
      var H = g.get(e);
      if (H && g.get(r))
        return H == r;
      var X = -1, Q = !0, J = m & b ? new lr() : void 0;
      for (g.set(e, r), g.set(r, e); ++X < k; ) {
        var ae = e[X], ie = r[X];
        if (i)
          var Se = _ ? i(ie, ae, X, r, e, g) : i(ae, ie, X, e, r, g);
        if (Se !== void 0) {
          if (Se)
            continue;
          Q = !1;
          break;
        }
        if (J) {
          if (!je(r, function(pe, ve) {
            if (!J.has(ve) && (ae === pe || t(ae, pe, i, m, g)))
              return J.add(ve);
          })) {
            Q = !1;
            break;
          }
        } else if (!(ae === ie || t(ae, ie, i, m, g))) {
          Q = !1;
          break;
        }
      }
      return g.delete(e), g.delete(r), Q;
    }
    function fn(e, r, t, i, m, g, _) {
      switch (t) {
        case S:
          if (e.byteLength != r.byteLength || e.byteOffset != r.byteOffset)
            return !1;
          e = e.buffer, r = r.buffer;
        case y:
          return !(e.byteLength != r.byteLength || !i(new ur(e), new ur(r)));
        case p:
        case D:
        case te:
          return Yr(+e, +r);
        case L:
          return e.name == r.name && e.message == r.message;
        case Z:
        case ne:
          return e == r + "";
        case $:
          var k = tr;
        case ue:
          var N = g & x;
          if (k || (k = Be), e.size != r.size && !N)
            return !1;
          var H = _.get(e);
          if (H)
            return H == r;
          g |= b, _.set(e, r);
          var X = zr(k(e), k(r), i, m, g, _);
          return _.delete(e), X;
        case c:
          if (Or)
            return Or.call(e) == Or.call(r);
      }
      return !1;
    }
    function dn(e, r, t, i, m, g) {
      var _ = m & x, k = xr(e), N = k.length, H = xr(r), X = H.length;
      if (N != X && !_)
        return !1;
      for (var Q = N; Q--; ) {
        var J = k[Q];
        if (!(_ ? J in r : K.call(r, J)))
          return !1;
      }
      var ae = g.get(e);
      if (ae && g.get(r))
        return ae == r;
      var ie = !0;
      g.set(e, r), g.set(r, e);
      for (var Se = _; ++Q < N; ) {
        J = k[Q];
        var pe = e[J], ve = r[J];
        if (i)
          var et = _ ? i(ve, pe, J, r, e, g) : i(pe, ve, J, e, r, g);
        if (!(et === void 0 ? pe === ve || t(pe, ve, i, m, g) : et)) {
          ie = !1;
          break;
        }
        Se || (Se = J == "constructor");
      }
      if (ie && !Se) {
        var hr = e.constructor, pr = r.constructor;
        hr != pr && "constructor" in e && "constructor" in r && !(typeof hr == "function" && hr instanceof hr && typeof pr == "function" && pr instanceof pr) && (ie = !1);
      }
      return g.delete(e), g.delete(r), ie;
    }
    function fr(e, r) {
      var t = e.__data__;
      return xn(r) ? t[typeof r == "string" ? "string" : "hash"] : t.map;
    }
    function mn(e) {
      for (var r = xr(e), t = r.length; t--; ) {
        var i = r[t], m = e[i];
        r[t] = [i, m, Kr(m)];
      }
      return r;
    }
    function qe(e, r) {
      var t = rr(e, r);
      return tn(t) ? t : void 0;
    }
    var ye = Qt;
    (h && ye(new h(new ArrayBuffer(1))) != S || E && ye(new E()) != $ || re && ye(re.resolve()) != w || W && ye(new W()) != ue || be && ye(new be()) != l) && (ye = function(e) {
      var r = de.call(e), t = r == F ? e.constructor : void 0, i = t ? Re(t) : void 0;
      if (i)
        switch (i) {
          case St:
            return S;
          case _t:
            return $;
          case wt:
            return w;
          case Tt:
            return ue;
          case Et:
            return l;
        }
      return r;
    });
    function An(e, r, t) {
      r = dr(r, e) ? [r] : Hr(r);
      for (var i, m = -1, _ = r.length; ++m < _; ) {
        var g = mr(r[m]);
        if (!(i = e != null && t(e, g)))
          break;
        e = e[g];
      }
      if (i)
        return i;
      var _ = e ? e.length : 0;
      return !!_ && Nr(_) && Zr(g, _) && (he(e) || Xr(e));
    }
    function Zr(e, r) {
      return r = r ?? R, !!r && (typeof e == "number" || Ye.test(e)) && e > -1 && e % 1 == 0 && e < r;
    }
    function dr(e, r) {
      if (he(e))
        return !1;
      var t = typeof e;
      return t == "number" || t == "symbol" || t == "boolean" || e == null || Ur(e) ? !0 : He.test(e) || !fe.test(e) || r != null && e in Object(r);
    }
    function xn(e) {
      var r = typeof e;
      return r == "string" || r == "number" || r == "symbol" || r == "boolean" ? e !== "__proto__" : e === null;
    }
    function hn(e) {
      return !!ce && ce in e;
    }
    function pn(e) {
      var r = e && e.constructor, t = typeof r == "function" && r.prototype || f;
      return e === t;
    }
    function Kr(e) {
      return e === e && !We(e);
    }
    function Jr(e, r) {
      return function(t) {
        return t == null ? !1 : t[e] === r && (r !== void 0 || e in Object(t));
      };
    }
    var bn = Pr(function(e) {
      e = Sn(e);
      var r = [];
      return Pe.test(e) && r.push(""), e.replace(ze, function(t, i, m, g) {
        r.push(m ? g.replace(Ke, "$1") : i || t);
      }), r;
    });
    function mr(e) {
      if (typeof e == "string" || Ur(e))
        return e;
      var r = e + "";
      return r == "0" && 1 / e == -1 / 0 ? "-0" : r;
    }
    function Re(e) {
      if (e != null) {
        try {
          return nr.call(e);
        } catch {
        }
        try {
          return e + "";
        } catch {
        }
      }
      return "";
    }
    function Pr(e, r) {
      if (typeof e != "function" || r && typeof r != "function")
        throw new TypeError(u);
      var t = function() {
        var i = arguments, m = r ? r.apply(this, i) : i[0], g = t.cache;
        if (g.has(m))
          return g.get(m);
        var _ = e.apply(this, i);
        return t.cache = g.set(m, _), _;
      };
      return t.cache = new (Pr.Cache || Ae)(), t;
    }
    Pr.Cache = Ae;
    function Yr(e, r) {
      return e === r || e !== e && r !== r;
    }
    function Xr(e) {
      return yn(e) && K.call(e, "callee") && (!Rr.call(e, "callee") || de.call(e) == U);
    }
    var he = Array.isArray;
    function Qr(e) {
      return e != null && Nr(e.length) && !Lr(e);
    }
    function yn(e) {
      return Ar(e) && Qr(e);
    }
    function Lr(e) {
      var r = We(e) ? de.call(e) : "";
      return r == G || r == j;
    }
    function Nr(e) {
      return typeof e == "number" && e > -1 && e % 1 == 0 && e <= R;
    }
    function We(e) {
      var r = typeof e;
      return !!e && (r == "object" || r == "function");
    }
    function Ar(e) {
      return !!e && typeof e == "object";
    }
    function Ur(e) {
      return typeof e == "symbol" || Ar(e) && de.call(e) == c;
    }
    var Vr = De ? er(De) : nn;
    function Sn(e) {
      return e == null ? "" : ln(e);
    }
    function _n(e, r, t) {
      var i = e == null ? void 0 : Wr(e, r);
      return i === void 0 ? t : i;
    }
    function wn(e, r) {
      return e != null && An(e, r, Vt);
    }
    function xr(e) {
      return Qr(e) ? Kt(e) : an(e);
    }
    function Tn(e, r, t) {
      var i = he(e) || Vr(e);
      if (r = sn(r), t == null)
        if (i || We(e)) {
          var m = e.constructor;
          i ? t = he(e) ? new m() : [] : t = Lr(m) ? Jt(Er(e)) : {};
        } else
          t = {};
      return (i ? Ve : Xt)(e, function(g, _, k) {
        return r(t, g, _, k);
      }), t;
    }
    function En(e) {
      return e;
    }
    function Cn(e) {
      return dr(e) ? _e(mr(e)) : cn(e);
    }
    s.exports = Tn;
  })(ar, ar.exports)), ar.exports;
}
var Bn = Gn();
const ot = /* @__PURE__ */ wr(Bn);
class br extends Error {
  constructor({ message: a, status: u }) {
    super(a);
    z(this, "status");
    this.message = a, this.status = u;
  }
}
var ht = /* @__PURE__ */ ((s) => (s.GET = "GET", s.POST = "POST", s.PUT = "PUT", s.DELETE = "DELETE", s.PATCH = "PATCH", s))(ht || {});
const Oe = class Oe {
  constructor(n, a) {
    z(this, "baseUrl");
    z(this, "userStorage");
    this.baseUrl = n, Oe.MAX_RETRY_COUNT = 3, Oe.UNAUTHORIZED_CODE = 401, this.userStorage = a;
  }
  /**
   *
   * @param url
   * @param method
   * @param data
   * @returns
   */
  async request(n, a, u, d = 0, b = !0) {
    var T;
    const x = `${this.baseUrl}${n}`, { headerContentType: R, body: U } = this.preparePayload(u);
    try {
      const p = await fetch(x, {
        method: a,
        ...a === "GET" ? {} : { body: U },
        headers: {
          ...R ? { "Content-Type": R } : {},
          Authorization: await this.getAuthToken()
        }
      });
      if (!p)
        throw new Error("Error in fetching data, please try again.");
      const D = await p.json();
      let L;
      if (b ? L = this.toCamelCase(D) : L = D, !p.ok) {
        if ((T = D.detail) != null && T.includes("expired") && d < Oe.MAX_RETRY_COUNT)
          return await this.refreshToken(), await this.request(n, a, u, d + 1, b);
        throw new br({
          status: p.status || 500,
          message: this.getErrorText(L)
        });
      }
      return L;
    } catch (p) {
      throw p.status ? new br({ message: p.message, status: p.status }) : p.cause ? new Error(p.cause) : new Error(p);
    }
  }
  async requestWithoutAuth(n, a, u) {
    const d = `${this.baseUrl}${n}`, { headerContentType: b, body: x } = this.preparePayload(u);
    try {
      const R = await fetch(d, {
        method: a,
        ...a === "GET" ? {} : { body: x },
        headers: {
          ...b ? { "Content-Type": b } : {}
        }
      });
      if (!R)
        throw new Error("Error in fetching data, please try again.");
      const U = await R.json(), T = this.toCamelCase(U);
      if (!R.ok)
        throw new br({
          status: R.status || 500,
          message: this.getErrorText(T)
        });
      return T;
    } catch (R) {
      return this.handleError(R), null;
    }
  }
  /**
   *
   * @param url
   * @returns
   */
  async getAuthToken() {
    const n = await this.userStorage.get();
    return n.accessToken ? `Bearer ${n.accessToken}` : "";
  }
  async refreshToken() {
    const n = await this.userStorage.get();
    if (!n.refreshToken) return;
    const a = await fetch(`${this.baseUrl}${_r.REFRESH_ACCESS_TOKEN}`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ refresh_token: n.refreshToken })
    });
    if (!a.ok)
      throw new Error("Failed to refresh token");
    const u = await a.json();
    await this.userStorage.set((d) => ({
      ...d,
      accessToken: u.token,
      refreshToken: u.refresh_token
    }));
  }
  /**
   *
   * @param body
   * @returns
   */
  preparePayload(n) {
    if (n instanceof FormData)
      return {
        headerContentType: "",
        body: n
      };
    try {
      return {
        headerContentType: "application/json",
        body: JSON.stringify(this.toSnakeCase(n))
      };
    } catch (a) {
      throw new Error(a);
    }
  }
  /**
   *
   * @param err
   * @returns
   */
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  getErrorText(n) {
    var a, u;
    return typeof (n == null ? void 0 : n.message) == "string" ? n.message : typeof (n == null ? void 0 : n.detail) == "string" ? n.detail : Array.isArray(n == null ? void 0 : n.detail) ? `${(a = n.detail[0]) == null ? void 0 : a.msg} ${((u = n.detail[0]) == null ? void 0 : u.loc[1]) || ""}` : "Server error, please try again";
  }
  /**
   *
   * @param e
   */
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  handleError(n) {
    throw n.status ? new br({ message: n.message, status: n.status }) : n.cause ? new Error(n.cause) : new Error(n);
  }
  /**
   *
   * @param obj
   * @returns
   */
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  toCamelCase(n) {
    return ot(n, (a, u, d, b) => {
      const x = Array.isArray(b) ? d : Nn(d);
      a[x] = st(u) ? this.toCamelCase(u) : u;
    });
  }
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  toSnakeCase(n) {
    return ot(n, (a, u, d, b) => {
      const x = Array.isArray(b) ? d : jn(d);
      a[x] = st(u) ? this.toSnakeCase(u) : u;
    });
  }
};
z(Oe, "MAX_RETRY_COUNT"), z(Oe, "UNAUTHORIZED_CODE");
let Gr = Oe;
var $n = { CEB_BASE_API_URL: "https://maskara-main-529622734204.us-central1.run.app" };
const Fn = $n.CEB_BASE_API_URL;
var Ie;
(function(s) {
  s.Local = "local", s.Sync = "sync", s.Managed = "managed", s.Session = "session";
})(Ie || (Ie = {}));
var Br;
(function(s) {
  s.ExtensionPagesOnly = "TRUSTED_CONTEXTS", s.ExtensionPagesAndContentScripts = "TRUSTED_AND_UNTRUSTED_CONTEXTS";
})(Br || (Br = {}));
const V = globalThis.chrome, ut = async (s, n) => {
  const a = (d) => typeof d == "function", u = (d) => (
    // Use ReturnType to infer the return type of the function and check if it's a Promise
    d instanceof Promise
  );
  return a(s) ? (u(s), s(n)) : s;
};
let ct = !1;
const lt = (s) => {
  if (V && !V.storage[s])
    throw new Error(`"storage" permission in manifest.ts: "storage ${s}" isn't defined`);
}, Fr = (s, n, a) => {
  var te, F;
  let u = null, d = !1, b = [];
  const x = (a == null ? void 0 : a.storageEnum) ?? Ie.Local, R = (a == null ? void 0 : a.liveUpdate) ?? !1, U = ((te = a == null ? void 0 : a.serialization) == null ? void 0 : te.serialize) ?? ((w) => w), T = ((F = a == null ? void 0 : a.serialization) == null ? void 0 : F.deserialize) ?? ((w) => w);
  ct === !1 && x === Ie.Session && (a == null ? void 0 : a.sessionAccessForContentScripts) === !0 && (lt(x), V == null || V.storage[x].setAccessLevel({
    accessLevel: Br.ExtensionPagesAndContentScripts
  }).catch((w) => {
    console.error(w), console.error("Please call .setAccessLevel() into different context, like a background script.");
  }), ct = !0);
  const p = async () => {
    lt(x);
    const w = await (V == null ? void 0 : V.storage[x].get([s]));
    return w ? T(w[s]) ?? n : n;
  }, D = async (w) => {
    d || (u = await p()), u = await ut(w, u), await (V == null ? void 0 : V.storage[x].set({ [s]: U(u) })), j();
  }, L = (w) => (b = [...b, w], () => {
    b = b.filter((Z) => Z !== w);
  }), G = () => u, j = () => {
    b.forEach((w) => w());
  }, $ = async (w) => {
    if (w[s] === void 0)
      return;
    const Z = T(w[s].newValue);
    u !== Z && (u = await ut(Z, u), j());
  };
  return p().then((w) => {
    u = w, d = !0, j();
  }), R && (V == null || V.storage[x].onChanged.addListener($)), {
    get: p,
    set: D,
    getSnapshot: G,
    subscribe: L
  };
};
var gt;
(function(s) {
  s.Basic = "Basic", s.Premium = "Premium", s.Pro = "Pro";
})(gt || (gt = {}));
var $r;
(function(s) {
  s.IDLE = "idle", s.LOADING = "loading", s.STREAMING = "streaming", s.ERROR = "error";
})($r || ($r = {}));
const qn = Fr("theme-storage-key", {
  theme: "light",
  isLight: !0
}, {
  storageEnum: Ie.Local,
  liveUpdate: !0
}), ft = Fr("maskara-user-storage-key", {
  displayName: null,
  email: null,
  accessToken: null,
  refreshToken: null,
  planName: null,
  generations: null,
  photoURL: null
}, {
  storageEnum: Ie.Local,
  liveUpdate: !0
}), dt = Fr("maskara-stream-request-storage-key", {
  state: $r.IDLE
}, {
  storageEnum: Ie.Local,
  liveUpdate: !0
}), or = {
  ...ft,
  clear: async () => {
    await ft.set({
      displayName: null,
      email: null,
      accessToken: null,
      refreshToken: null,
      planName: null,
      generations: null,
      photoURL: null
    });
  }
};
({
  ...qn
});
class Wn extends Gr {
  constructor(n, a) {
    super(n, a), this.getUserProfile = this.getUserProfile.bind(this);
  }
  async getUserProfile() {
    return await this.request(_r.GET_USER_INFO, ht.GET);
  }
}
const Sr = new Wn(Fn, or);
var ge = /* @__PURE__ */ ((s) => (s.SIGN_IN = "SIGN_IN", s.SIGN_OUT = "SIGN_OUT", s.GENERATE_PROMPT = "GENERATE_PROMPT", s.STOP_STREAMING = "STOP_STREAMING", s.STREAM_START = "STREAM_START", s.STREAM_CHUNK = "STREAM_CHUNK", s.STREAM_FINISH = "STREAM_FINISH", s.TAB_UPDATED = "TAB_UPDATED", s))(ge || {});
const ir = {
  ref: ""
}, Hn = (s) => {
  const [n, a] = s.split(/\n(?=data: )/);
  if (s && n && a) {
    const u = n.replace(/^event:\s*/, "").trim(), d = a.replace(/^data:\s*|\n\n$/g, "");
    return ir.ref = s, {
      type: u,
      value: d
    };
  }
  if (s.startsWith("data:")) {
    const u = ir.ref.replace(/^event:\s*/, "").trim() ?? "stream_event";
    return ir.ref = s, {
      type: u,
      value: s.replace(/^data:\s*|\n\n$/g, "")
      // extract content replace chunk delimiters
    };
  }
  return ir.ref = s, {
    type: "usage",
    value: ""
  };
}, zn = 10, Zn = (s, n) => {
  const a = new Uint8Array(n);
  let u = 0;
  for (const d of s)
    a.set(d, u), u += d.length;
  return s.length = 0, a;
}, Kn = async ({
  stream: s,
  onStreamEvent: n
}) => {
  const a = s.getReader(), u = new TextDecoder(), d = [];
  let b = 0;
  for (; ; ) {
    const { value: x } = await a.read();
    if (x && (d.push(x), b += x.length, x[x.length - 1] !== zn))
      continue;
    if (d.length === 0) {
      ir.ref = "";
      break;
    }
    const R = Zn(d, b);
    b = 0;
    const U = u.decode(R, { stream: !0 }).split(/\n(?=event: )/).map(Hn);
    for (const { type: T, value: p } of U)
      switch (T) {
        case "stream_event":
          await (n == null ? void 0 : n(p));
          break;
        case "token_usage":
        case "status":
        case "usage":
          break;
        default: {
          console.log(`Unknown stream part type: ${T}`);
          break;
        }
      }
  }
}, mt = async ({
  stream: s,
  onFinish: n,
  tabIdSource: a
}) => {
  await Kn({
    stream: s,
    onStreamEvent: async (u) => {
      chrome.tabs.sendMessage(a, {
        type: ge.STREAM_CHUNK,
        chunk: u
      });
    }
  }), chrome.tabs.sendMessage(a, {
    type: ge.STREAM_FINISH
  }), n == null || n();
};
var pt = { CEB_BASE_API_URL: "https://maskara-main-529622734204.us-central1.run.app", CEB_BASE_WEBSITE_URL: "https://www.maskara.ai" };
const At = pt.CEB_BASE_API_URL, bt = pt.CEB_BASE_WEBSITE_URL, Jn = (s) => {
  const a = new URL(s).pathname.split("/").pop();
  return a && a.match(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/) ? a : null;
};
var le = /* @__PURE__ */ ((s) => (s.IDLE = "idle", s.LOADING = "loading", s.STREAMING = "streaming", s.ERROR = "error", s))(le || {});
class Yn {
  constructor(n, a) {
    z(this, "userStorage");
    z(this, "sendResponse");
    return this.userStorage = n, this.sendResponse = a, this;
  }
  async execute({ payload: n }) {
    await this.userStorage.set({
      displayName: n.displayName,
      email: n.email,
      accessToken: n.accessToken,
      refreshToken: n.refreshToken,
      planName: null,
      generations: null,
      photoURL: n.photoUrl ?? null
    });
    const a = await Sr.getUserProfile();
    await this.userStorage.set((u) => ({
      ...u,
      planName: a.planName,
      generations: a.generations
    })), this.sendResponse({ statusCode: 200, data: "[MBE] Signed in successfully" });
  }
}
class yt {
  constructor(n, a) {
    z(this, "userStorage");
    z(this, "sendResponse");
    this.userStorage = n, this.sendResponse = a;
  }
  async execute() {
    this.userStorage.clear(), this.sendResponse({ statusCode: 200, data: "[MBE] Signed out successfully" });
  }
}
class Xn {
  constructor(n, a, u, d) {
    z(this, "userStorage");
    z(this, "sendResponse");
    z(this, "streamRequestStorageState");
    z(this, "tabIdSource");
    this.userStorage = n, this.sendResponse = u, this.streamRequestStorageState = a, this.tabIdSource = d;
  }
  async execute({ prompt: n, source: a }, u) {
    var U;
    const d = await this.userStorage.get();
    if (!d.accessToken) {
      chrome.tabs.create({
        url: `${bt}${xt.SIGN_IN}`
      });
      return;
    }
    if (!n) {
      this.sendResponse({ statusCode: 400, error: "Prompt is required" });
      return;
    }
    const b = await this.streamRequestStorageState.get();
    if (b.state === le.STREAMING || b.state === le.LOADING) {
      this.sendResponse({ statusCode: 400, error: "A prompt is already being generated" });
      return;
    }
    await this.streamRequestStorageState.set((T) => ({
      ...T,
      state: le.LOADING
    }));
    let x = null;
    const R = await chrome.tabs.query({ active: !0, currentWindow: !0 });
    R[0].url && (x = Jn(R[0].url) ?? null);
    try {
      const T = await fetch(`${At}${_r.ENHANCE_PROMPT}`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${d.accessToken}`
        },
        body: JSON.stringify({ user_query: n, source: a, chat_id: x }),
        signal: u.signal
      });
      if (!T.body)
        throw await this.streamRequestStorageState.set((p) => ({
          ...p,
          state: le.ERROR
        })), new Error("The response body is empty.");
      if (T.ok)
        chrome.tabs.sendMessage(this.tabIdSource, {
          type: ge.STREAM_START
        }), await this.streamRequestStorageState.set((p) => ({
          ...p,
          state: le.STREAMING
        })), mt({
          stream: T.body,
          tabIdSource: this.tabIdSource,
          onFinish: async () => {
            await this.streamRequestStorageState.set((D) => ({
              ...D,
              state: le.IDLE
            }));
            const p = await Sr.getUserProfile();
            await this.userStorage.set((D) => ({
              ...D,
              generations: p.generations
            }));
          }
        }), this.sendResponse({ statusCode: 200, data: "Prompt generated successfully" });
      else
        try {
          if ((U = (await T.json()).detail) != null && U.includes("expired")) {
            await Sr.refreshToken();
            const D = await this.userStorage.get(), L = await fetch(`${At}${_r.ENHANCE_PROMPT}`, {
              method: "POST",
              headers: {
                "Content-Type": "application/json",
                Authorization: `Bearer ${D.accessToken}`
              },
              body: JSON.stringify({ user_query: n, source: a }),
              signal: u.signal
            });
            if (!L.body)
              throw new Error("The refreshed response body is empty.");
            if (L.ok)
              chrome.tabs.sendMessage(this.tabIdSource, {
                type: ge.STREAM_START
              }), await this.streamRequestStorageState.set((G) => ({
                ...G,
                state: le.STREAMING
              })), mt({
                stream: L.body,
                tabIdSource: this.tabIdSource,
                onFinish: async () => {
                  await this.streamRequestStorageState.set((j) => ({
                    ...j,
                    state: le.IDLE
                  }));
                  const G = await Sr.getUserProfile();
                  await this.userStorage.set((j) => ({
                    ...j,
                    generations: G.generations
                  }));
                }
              }), this.sendResponse({ statusCode: 200, data: "Prompt generated successfully" });
            else
              throw new Error("Failed to refresh token");
          } else
            throw new Error("Failed to generate prompt");
        } catch (p) {
          throw this.sendResponse({ statusCode: 500, error: "Prompt generated with error" }), new Error(p);
        }
    } catch (T) {
      this.sendResponse({ statusCode: 500, error: T.message }), await this.streamRequestStorageState.set((p) => ({
        ...p,
        state: le.IDLE
      }));
    }
  }
}
class Qn {
  constructor(n, a) {
    z(this, "sendResponse");
    z(this, "streamRequestStorageState");
    this.streamRequestStorageState = n, this.sendResponse = a, this.streamRequestStorageState = n;
  }
  async execute(n) {
    n ? (n.abort(), n = null, await this.streamRequestStorageState.set((a) => ({
      ...a,
      state: le.IDLE
    })), this.sendResponse({ statusCode: 200, data: "Streaming stopped successfully" })) : this.sendResponse({ statusCode: 400, error: "No streaming to stop" });
  }
}
const jr = {
  abortController: null
}, Vn = (s, n, a) => {
  var u;
  if (n.id !== chrome.runtime.id)
    return !1;
  switch (s.type) {
    case ge.SIGN_OUT:
      return new yt(or, a).execute(), !0;
    case ge.GENERATE_PROMPT:
      return (u = n.tab) != null && u.id ? (jr.abortController = new AbortController(), new Xn(or, dt, a, n.tab.id).execute(
        s,
        jr.abortController
      ), !0) : (console.error("[MBE] Background: handleMessages: No tab id"), !1);
    case ge.STOP_STREAMING:
      return new Qn(dt, a).execute(
        jr.abortController
      ), !0;
    default:
      return !1;
  }
};
chrome.runtime.onMessage.addListener(Vn);
const es = (s, n, a) => {
  switch (s.type) {
    case ge.SIGN_IN:
      return new Yn(or, a).execute(s), !0;
    case ge.SIGN_OUT:
      return new yt(or, a).execute(), !0;
    default:
      return !1;
  }
};
chrome.runtime.onMessageExternal.addListener(es);
const rs = (s, n) => {
  n.url && chrome.tabs.query({ active: !0, currentWindow: !0 }, (a) => {
    a[0].id && chrome.tabs.sendMessage(a[0].id, {
      type: ge.TAB_UPDATED
    });
  });
};
chrome.tabs.onUpdated.addListener(rs);
const ts = (s) => {
  s.reason === "install" && chrome.tabs.create({ url: `${bt}${xt.SIGN_IN}` });
};
chrome.runtime.onInstalled.addListener(ts);
