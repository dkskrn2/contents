var _a2, _b, _c;
const h = typeof __SENTRY_DEBUG__ > "u" || __SENTRY_DEBUG__, g = globalThis, L = "10.23.0";
function ge() {
  return _e(g), g;
}
function _e(e) {
  const t = e.__SENTRY__ = e.__SENTRY__ || {};
  return t.version = t.version || L, t[L] = t[L] || {};
}
function q(e, t, n = g) {
  const r = n.__SENTRY__ = n.__SENTRY__ || {}, s = r[L] = r[L] || {};
  return s[e] || (s[e] = t());
}
const er = ["debug", "info", "warn", "error", "log", "assert", "trace"], tr = "Sentry Logger ", pe = {};
function z(e) {
  if (!("console" in g))
    return e();
  const t = g.console, n = {}, r = Object.keys(pe);
  r.forEach((s) => {
    const o = pe[s];
    n[s] = t[s], t[s] = o;
  });
  try {
    return e();
  } finally {
    r.forEach((s) => {
      t[s] = n[s];
    });
  }
}
function nr() {
  Ve().enabled = true;
}
function rr() {
  Ve().enabled = false;
}
function fn() {
  return Ve().enabled;
}
function sr(...e) {
  Ke("log", ...e);
}
function or(...e) {
  Ke("warn", ...e);
}
function ir(...e) {
  Ke("error", ...e);
}
function Ke(e, ...t) {
  h && fn() && z(() => {
    g.console[e](`${tr}[${e}]:`, ...t);
  });
}
function Ve() {
  return h ? q("loggerSettings", () => ({ enabled: false })) : { enabled: false };
}
const p = { enable: nr, disable: rr, isEnabled: fn, log: sr, warn: or, error: ir }, ln = 50, M = "?", ht = /\(error: (.*)\)/, mt = /captureMessage|captureException/;
function dn(...e) {
  const t = e.sort((n, r) => n[0] - r[0]).map((n) => n[1]);
  return (n, r = 0, s = 0) => {
    const o = [], i = n.split(`
`);
    for (let a = r; a < i.length; a++) {
      let c = i[a];
      c.length > 1024 && (c = c.slice(0, 1024));
      const u = ht.test(c) ? c.replace(ht, "$1") : c;
      if (!u.match(/\S*Error: /)) {
        for (const f of t) {
          const l = f(u);
          if (l) {
            o.push(l);
            break;
          }
        }
        if (o.length >= ln + s)
          break;
      }
    }
    return cr(o.slice(s));
  };
}
function ar(e) {
  return Array.isArray(e) ? dn(...e) : e;
}
function cr(e) {
  if (!e.length)
    return [];
  const t = Array.from(e);
  return /sentryWrapped/.test(oe(t).function || "") && t.pop(), t.reverse(), mt.test(oe(t).function || "") && (t.pop(), mt.test(oe(t).function || "") && t.pop()), t.slice(0, ln).map((n) => ({ ...n, filename: n.filename || oe(t).filename, function: n.function || M }));
}
function oe(e) {
  return e[e.length - 1] || {};
}
const ke = "<anonymous>";
function N(e) {
  try {
    return !e || typeof e != "function" ? ke : e.name || ke;
  } catch {
    return ke;
  }
}
function gt(e) {
  const t = e.exception;
  if (t) {
    const n = [];
    try {
      return t.values.forEach((r) => {
        r.stacktrace.frames && n.push(...r.stacktrace.frames);
      }), n;
    } catch {
      return;
    }
  }
}
const ue = {}, _t = {};
function U(e, t) {
  ue[e] = ue[e] || [], ue[e].push(t);
}
function B(e, t) {
  if (!_t[e]) {
    _t[e] = true;
    try {
      t();
    } catch (n) {
      h && p.error(`Error while instrumenting ${e}`, n);
    }
  }
}
function w(e, t) {
  const n = e && ue[e];
  if (n)
    for (const r of n)
      try {
        r(t);
      } catch (s) {
        h && p.error(`Error while triggering instrumentation handler.
Type: ${e}
Name: ${N(r)}
Error:`, s);
      }
}
let Oe = null;
function ur(e) {
  const t = "error";
  U(t, e), B(t, fr);
}
function fr() {
  Oe = g.onerror, g.onerror = function(e, t, n, r, s) {
    return w("error", { column: r, error: s, line: n, msg: e, url: t }), Oe ? Oe.apply(this, arguments) : false;
  }, g.onerror.__SENTRY_INSTRUMENTED__ = true;
}
let Re = null;
function lr(e) {
  const t = "unhandledrejection";
  U(t, e), B(t, dr);
}
function dr() {
  Re = g.onunhandledrejection, g.onunhandledrejection = function(e) {
    return w("unhandledrejection", e), Re ? Re.apply(this, arguments) : true;
  }, g.onunhandledrejection.__SENTRY_INSTRUMENTED__ = true;
}
const pn = Object.prototype.toString;
function Je(e) {
  switch (pn.call(e)) {
    case "[object Error]":
    case "[object Exception]":
    case "[object DOMException]":
    case "[object WebAssembly.Exception]":
      return true;
    default:
      return P(e, Error);
  }
}
function Y(e, t) {
  return pn.call(e) === `[object ${t}]`;
}
function hn(e) {
  return Y(e, "ErrorEvent");
}
function yt(e) {
  return Y(e, "DOMError");
}
function pr(e) {
  return Y(e, "DOMException");
}
function O(e) {
  return Y(e, "String");
}
function Ze(e) {
  return typeof e == "object" && e !== null && "__sentry_template_string__" in e && "__sentry_template_values__" in e;
}
function ye(e) {
  return e === null || Ze(e) || typeof e != "object" && typeof e != "function";
}
function J(e) {
  return Y(e, "Object");
}
function Ee(e) {
  return typeof Event < "u" && P(e, Event);
}
function hr(e) {
  return typeof Element < "u" && P(e, Element);
}
function mr(e) {
  return Y(e, "RegExp");
}
function ee(e) {
  return !!((e == null ? void 0 : e.then) && typeof e.then == "function");
}
function gr(e) {
  return J(e) && "nativeEvent" in e && "preventDefault" in e && "stopPropagation" in e;
}
function P(e, t) {
  try {
    return e instanceof t;
  } catch {
    return false;
  }
}
function mn(e) {
  return !!(typeof e == "object" && e !== null && (e.__isVue || e._isVue));
}
function _r(e) {
  return typeof Request < "u" && P(e, Request);
}
const Qe = g, yr = 80;
function gn(e, t = {}) {
  if (!e)
    return "<unknown>";
  try {
    let n = e;
    const r = 5, s = [];
    let o = 0, i = 0;
    const a = " > ", c = a.length;
    let u;
    const f = Array.isArray(t) ? t : t.keyAttrs, l = !Array.isArray(t) && t.maxStringLength || yr;
    for (; n && o++ < r && (u = Er(n, f), !(u === "html" || o > 1 && i + s.length * c + u.length >= l)); )
      s.push(u), i += u.length, n = n.parentNode;
    return s.reverse().join(a);
  } catch {
    return "<unknown>";
  }
}
function Er(e, t) {
  const n = e, r = [];
  if (!(n == null ? void 0 : n.tagName))
    return "";
  if (Qe.HTMLElement && n instanceof HTMLElement && n.dataset) {
    if (n.dataset.sentryComponent)
      return n.dataset.sentryComponent;
    if (n.dataset.sentryElement)
      return n.dataset.sentryElement;
  }
  r.push(n.tagName.toLowerCase());
  const s = (t == null ? void 0 : t.length) ? t.filter((i) => n.getAttribute(i)).map((i) => [i, n.getAttribute(i)]) : null;
  if (s == null ? void 0 : s.length)
    s.forEach((i) => {
      r.push(`[${i[0]}="${i[1]}"]`);
    });
  else {
    n.id && r.push(`#${n.id}`);
    const i = n.className;
    if (i && O(i)) {
      const a = i.split(/\s+/);
      for (const c of a)
        r.push(`.${c}`);
    }
  }
  const o = ["aria-label", "type", "name", "title", "alt"];
  for (const i of o) {
    const a = n.getAttribute(i);
    a && r.push(`[${i}="${a}"]`);
  }
  return r.join("");
}
function et() {
  try {
    return Qe.document.location.href;
  } catch {
    return "";
  }
}
function Sr(e) {
  if (!Qe.HTMLElement)
    return null;
  let t = e;
  const n = 5;
  for (let r = 0; r < n; r++) {
    if (!t)
      return null;
    if (t instanceof HTMLElement) {
      if (t.dataset.sentryComponent)
        return t.dataset.sentryComponent;
      if (t.dataset.sentryElement)
        return t.dataset.sentryElement;
    }
    t = t.parentNode;
  }
  return null;
}
function he(e, t = 0) {
  return typeof e != "string" || t === 0 || e.length <= t ? e : `${e.slice(0, t)}...`;
}
function Et(e, t) {
  if (!Array.isArray(e))
    return "";
  const n = [];
  for (let r = 0; r < e.length; r++) {
    const s = e[r];
    try {
      mn(s) ? n.push("[VueViewModel]") : n.push(String(s));
    } catch {
      n.push("[value cannot be serialized]");
    }
  }
  return n.join(t);
}
function fe(e, t, n = false) {
  return O(e) ? mr(t) ? t.test(e) : O(t) ? n ? e === t : e.includes(t) : false : false;
}
function Se(e, t = [], n = false) {
  return t.some((r) => fe(e, r, n));
}
function I(e, t, n) {
  if (!(t in e))
    return;
  const r = e[t];
  if (typeof r != "function")
    return;
  const s = n(r);
  typeof s == "function" && _n(s, r);
  try {
    e[t] = s;
  } catch {
    h && p.log(`Failed to replace method "${t}" in object`, e);
  }
}
function F(e, t, n) {
  try {
    Object.defineProperty(e, t, { value: n, writable: true, configurable: true });
  } catch {
    h && p.log(`Failed to add non-enumerable property "${t}" to object`, e);
  }
}
function _n(e, t) {
  try {
    const n = t.prototype || {};
    e.prototype = t.prototype = n, F(e, "__sentry_original__", t);
  } catch {
  }
}
function tt(e) {
  return e.__sentry_original__;
}
function yn(e) {
  if (Je(e))
    return { message: e.message, name: e.name, stack: e.stack, ...bt(e) };
  if (Ee(e)) {
    const t = { type: e.type, target: St(e.target), currentTarget: St(e.currentTarget), ...bt(e) };
    return typeof CustomEvent < "u" && P(e, CustomEvent) && (t.detail = e.detail), t;
  } else
    return e;
}
function St(e) {
  try {
    return hr(e) ? gn(e) : Object.prototype.toString.call(e);
  } catch {
    return "<unknown>";
  }
}
function bt(e) {
  if (typeof e == "object" && e !== null) {
    const t = {};
    for (const n in e)
      Object.prototype.hasOwnProperty.call(e, n) && (t[n] = e[n]);
    return t;
  } else
    return {};
}
function br(e, t = 40) {
  const n = Object.keys(yn(e));
  n.sort();
  const r = n[0];
  if (!r)
    return "[object has no keys]";
  if (r.length >= t)
    return he(r, t);
  for (let s = n.length; s > 0; s--) {
    const o = n.slice(0, s).join(", ");
    if (!(o.length > t))
      return s === n.length ? o : he(o, t);
  }
  return "";
}
function Ir() {
  const e = g;
  return e.crypto || e.msCrypto;
}
let xe;
function Tr() {
  return Math.random() * 16;
}
function T(e = Ir()) {
  try {
    if (e == null ? void 0 : e.randomUUID)
      return e.randomUUID().replace(/-/g, "");
  } catch {
  }
  return xe || (xe = "10000000100040008000" + 1e11), xe.replace(/[018]/g, (t) => (t ^ (Tr() & 15) >> t / 4).toString(16));
}
function En(e) {
  var _a3, _b2;
  return (_b2 = (_a3 = e.exception) == null ? void 0 : _a3.values) == null ? void 0 : _b2[0];
}
function A(e) {
  const { message: t, event_id: n } = e;
  if (t)
    return t;
  const r = En(e);
  return r ? r.type && r.value ? `${r.type}: ${r.value}` : r.type || r.value || n || "<unknown>" : n || "<unknown>";
}
function Ae(e, t, n) {
  const r = e.exception = e.exception || {}, s = r.values = r.values || [], o = s[0] = s[0] || {};
  o.value || (o.value = t || ""), o.type || (o.type = n || "Error");
}
function j(e, t) {
  const n = En(e);
  if (!n)
    return;
  const r = { type: "generic", handled: true }, s = n.mechanism;
  if (n.mechanism = { ...r, ...s, ...t }, t && "data" in t) {
    const o = { ...s == null ? void 0 : s.data, ...t.data };
    n.mechanism.data = o;
  }
}
function It(e) {
  if (wr(e))
    return true;
  try {
    F(e, "__sentry_captured__", true);
  } catch {
  }
  return false;
}
function wr(e) {
  try {
    return e.__sentry_captured__;
  } catch {
  }
}
const Sn = 1e3;
function te() {
  return Date.now() / Sn;
}
function vr() {
  const { performance: e } = g;
  if (!(e == null ? void 0 : e.now) || !e.timeOrigin)
    return te;
  const t = e.timeOrigin;
  return () => (t + e.now()) / Sn;
}
let Tt;
function R() {
  return (Tt ?? (Tt = vr()))();
}
function kr(e) {
  const t = R(), n = { sid: T(), init: true, timestamp: t, started: t, duration: 0, status: "ok", errors: 0, ignoreDuration: false, toJSON: () => Rr(n) };
  return e && H(n, e), n;
}
function H(e, t = {}) {
  if (t.user && (!e.ipAddress && t.user.ip_address && (e.ipAddress = t.user.ip_address), !e.did && !t.did && (e.did = t.user.id || t.user.email || t.user.username)), e.timestamp = t.timestamp || R(), t.abnormal_mechanism && (e.abnormal_mechanism = t.abnormal_mechanism), t.ignoreDuration && (e.ignoreDuration = t.ignoreDuration), t.sid && (e.sid = t.sid.length === 32 ? t.sid : T()), t.init !== void 0 && (e.init = t.init), !e.did && t.did && (e.did = `${t.did}`), typeof t.started == "number" && (e.started = t.started), e.ignoreDuration)
    e.duration = void 0;
  else if (typeof t.duration == "number")
    e.duration = t.duration;
  else {
    const n = e.timestamp - e.started;
    e.duration = n >= 0 ? n : 0;
  }
  t.release && (e.release = t.release), t.environment && (e.environment = t.environment), !e.ipAddress && t.ipAddress && (e.ipAddress = t.ipAddress), !e.userAgent && t.userAgent && (e.userAgent = t.userAgent), typeof t.errors == "number" && (e.errors = t.errors), t.status && (e.status = t.status);
}
function Or(e, t) {
  let n = {};
  t ? n = { status: t } : e.status === "ok" && (n = { status: "exited" }), H(e, n);
}
function Rr(e) {
  return { sid: `${e.sid}`, init: e.init, started: new Date(e.started * 1e3).toISOString(), timestamp: new Date(e.timestamp * 1e3).toISOString(), status: e.status, errors: e.errors, did: typeof e.did == "number" || typeof e.did == "string" ? `${e.did}` : void 0, duration: e.duration, abnormal_mechanism: e.abnormal_mechanism, attrs: { release: e.release, environment: e.environment, ip_address: e.ipAddress, user_agent: e.userAgent } };
}
function ne(e, t, n = 2) {
  if (!t || typeof t != "object" || n <= 0)
    return t;
  if (e && Object.keys(t).length === 0)
    return e;
  const r = { ...e };
  for (const s in t)
    Object.prototype.hasOwnProperty.call(t, s) && (r[s] = ne(r[s], t[s], n - 1));
  return r;
}
function wt() {
  return T();
}
function bn() {
  return T().substring(16);
}
const Le = "_sentrySpan";
function vt(e, t) {
  t ? F(e, Le, t) : delete e[Le];
}
function kt(e) {
  return e[Le];
}
const xr = 100;
class v {
  constructor() {
    this._notifyingListeners = false, this._scopeListeners = [], this._eventProcessors = [], this._breadcrumbs = [], this._attachments = [], this._user = {}, this._tags = {}, this._extra = {}, this._contexts = {}, this._sdkProcessingMetadata = {}, this._propagationContext = { traceId: wt(), sampleRand: Math.random() };
  }
  clone() {
    const t = new v();
    return t._breadcrumbs = [...this._breadcrumbs], t._tags = { ...this._tags }, t._extra = { ...this._extra }, t._contexts = { ...this._contexts }, this._contexts.flags && (t._contexts.flags = { values: [...this._contexts.flags.values] }), t._user = this._user, t._level = this._level, t._session = this._session, t._transactionName = this._transactionName, t._fingerprint = this._fingerprint, t._eventProcessors = [...this._eventProcessors], t._attachments = [...this._attachments], t._sdkProcessingMetadata = { ...this._sdkProcessingMetadata }, t._propagationContext = { ...this._propagationContext }, t._client = this._client, t._lastEventId = this._lastEventId, vt(t, kt(this)), t;
  }
  setClient(t) {
    this._client = t;
  }
  setLastEventId(t) {
    this._lastEventId = t;
  }
  getClient() {
    return this._client;
  }
  lastEventId() {
    return this._lastEventId;
  }
  addScopeListener(t) {
    this._scopeListeners.push(t);
  }
  addEventProcessor(t) {
    return this._eventProcessors.push(t), this;
  }
  setUser(t) {
    return this._user = t || { email: void 0, id: void 0, ip_address: void 0, username: void 0 }, this._session && H(this._session, { user: t }), this._notifyScopeListeners(), this;
  }
  getUser() {
    return this._user;
  }
  setTags(t) {
    return this._tags = { ...this._tags, ...t }, this._notifyScopeListeners(), this;
  }
  setTag(t, n) {
    return this._tags = { ...this._tags, [t]: n }, this._notifyScopeListeners(), this;
  }
  setExtras(t) {
    return this._extra = { ...this._extra, ...t }, this._notifyScopeListeners(), this;
  }
  setExtra(t, n) {
    return this._extra = { ...this._extra, [t]: n }, this._notifyScopeListeners(), this;
  }
  setFingerprint(t) {
    return this._fingerprint = t, this._notifyScopeListeners(), this;
  }
  setLevel(t) {
    return this._level = t, this._notifyScopeListeners(), this;
  }
  setTransactionName(t) {
    return this._transactionName = t, this._notifyScopeListeners(), this;
  }
  setContext(t, n) {
    return n === null ? delete this._contexts[t] : this._contexts[t] = n, this._notifyScopeListeners(), this;
  }
  setSession(t) {
    return t ? this._session = t : delete this._session, this._notifyScopeListeners(), this;
  }
  getSession() {
    return this._session;
  }
  update(t) {
    if (!t)
      return this;
    const n = typeof t == "function" ? t(this) : t, r = n instanceof v ? n.getScopeData() : J(n) ? t : void 0, { tags: s, extra: o, user: i, contexts: a, level: c, fingerprint: u = [], propagationContext: f } = r || {};
    return this._tags = { ...this._tags, ...s }, this._extra = { ...this._extra, ...o }, this._contexts = { ...this._contexts, ...a }, i && Object.keys(i).length && (this._user = i), c && (this._level = c), u.length && (this._fingerprint = u), f && (this._propagationContext = f), this;
  }
  clear() {
    return this._breadcrumbs = [], this._tags = {}, this._extra = {}, this._user = {}, this._contexts = {}, this._level = void 0, this._transactionName = void 0, this._fingerprint = void 0, this._session = void 0, vt(this, void 0), this._attachments = [], this.setPropagationContext({ traceId: wt(), sampleRand: Math.random() }), this._notifyScopeListeners(), this;
  }
  addBreadcrumb(t, n) {
    var _a3;
    const r = typeof n == "number" ? n : xr;
    if (r <= 0)
      return this;
    const s = { timestamp: te(), ...t, message: t.message ? he(t.message, 2048) : t.message };
    return this._breadcrumbs.push(s), this._breadcrumbs.length > r && (this._breadcrumbs = this._breadcrumbs.slice(-r), (_a3 = this._client) == null ? void 0 : _a3.recordDroppedEvent("buffer_overflow", "log_item")), this._notifyScopeListeners(), this;
  }
  getLastBreadcrumb() {
    return this._breadcrumbs[this._breadcrumbs.length - 1];
  }
  clearBreadcrumbs() {
    return this._breadcrumbs = [], this._notifyScopeListeners(), this;
  }
  addAttachment(t) {
    return this._attachments.push(t), this;
  }
  clearAttachments() {
    return this._attachments = [], this;
  }
  getScopeData() {
    return { breadcrumbs: this._breadcrumbs, attachments: this._attachments, contexts: this._contexts, tags: this._tags, extra: this._extra, user: this._user, level: this._level, fingerprint: this._fingerprint || [], eventProcessors: this._eventProcessors, propagationContext: this._propagationContext, sdkProcessingMetadata: this._sdkProcessingMetadata, transactionName: this._transactionName, span: kt(this) };
  }
  setSDKProcessingMetadata(t) {
    return this._sdkProcessingMetadata = ne(this._sdkProcessingMetadata, t, 2), this;
  }
  setPropagationContext(t) {
    return this._propagationContext = t, this;
  }
  getPropagationContext() {
    return this._propagationContext;
  }
  captureException(t, n) {
    const r = (n == null ? void 0 : n.event_id) || T();
    if (!this._client)
      return h && p.warn("No client configured on scope - will not capture exception!"), r;
    const s = new Error("Sentry syntheticException");
    return this._client.captureException(t, { originalException: t, syntheticException: s, ...n, event_id: r }, this), r;
  }
  captureMessage(t, n, r) {
    const s = (r == null ? void 0 : r.event_id) || T();
    if (!this._client)
      return h && p.warn("No client configured on scope - will not capture message!"), s;
    const o = new Error(t);
    return this._client.captureMessage(t, n, { originalException: t, syntheticException: o, ...r, event_id: s }, this), s;
  }
  captureEvent(t, n) {
    const r = (n == null ? void 0 : n.event_id) || T();
    return this._client ? (this._client.captureEvent(t, { ...n, event_id: r }, this), r) : (h && p.warn("No client configured on scope - will not capture event!"), r);
  }
  _notifyScopeListeners() {
    this._notifyingListeners || (this._notifyingListeners = true, this._scopeListeners.forEach((t) => {
      t(this);
    }), this._notifyingListeners = false);
  }
}
function Nr() {
  return q("defaultCurrentScope", () => new v());
}
function Pr() {
  return q("defaultIsolationScope", () => new v());
}
class Dr {
  constructor(t, n) {
    let r;
    t ? r = t : r = new v();
    let s;
    n ? s = n : s = new v(), this._stack = [{ scope: r }], this._isolationScope = s;
  }
  withScope(t) {
    const n = this._pushScope();
    let r;
    try {
      r = t(n);
    } catch (s) {
      throw this._popScope(), s;
    }
    return ee(r) ? r.then((s) => (this._popScope(), s), (s) => {
      throw this._popScope(), s;
    }) : (this._popScope(), r);
  }
  getClient() {
    return this.getStackTop().client;
  }
  getScope() {
    return this.getStackTop().scope;
  }
  getIsolationScope() {
    return this._isolationScope;
  }
  getStackTop() {
    return this._stack[this._stack.length - 1];
  }
  _pushScope() {
    const t = this.getScope().clone();
    return this._stack.push({ client: this.getClient(), scope: t }), t;
  }
  _popScope() {
    return this._stack.length <= 1 ? false : !!this._stack.pop();
  }
}
function W() {
  const e = ge(), t = _e(e);
  return t.stack = t.stack || new Dr(Nr(), Pr());
}
function Cr(e) {
  return W().withScope(e);
}
function Ar(e, t) {
  const n = W();
  return n.withScope(() => (n.getStackTop().scope = e, t(e)));
}
function Ot(e) {
  return W().withScope(() => e(W().getIsolationScope()));
}
function Lr() {
  return { withIsolationScope: Ot, withScope: Cr, withSetScope: Ar, withSetIsolationScope: (e, t) => Ot(t), getCurrentScope: () => W().getScope(), getIsolationScope: () => W().getIsolationScope() };
}
function nt(e) {
  const t = _e(e);
  return t.acs ? t.acs : Lr();
}
function D() {
  const e = ge();
  return nt(e).getCurrentScope();
}
function re() {
  const e = ge();
  return nt(e).getIsolationScope();
}
function Mr() {
  return q("globalScope", () => new v());
}
function Fr(...e) {
  const t = ge(), n = nt(t);
  if (e.length === 2) {
    const [r, s] = e;
    return r ? n.withSetScope(r, s) : n.withScope(s);
  }
  return n.withScope(e[0]);
}
function b() {
  return D().getClient();
}
function $r(e) {
  const t = e.getPropagationContext(), { traceId: n, parentSpanId: r, propagationSpanId: s } = t, o = { trace_id: n, span_id: s || bn() };
  return r && (o.parent_span_id = r), o;
}
const Ur = "sentry.source", Br = "sentry.sample_rate", jr = "sentry.previous_trace_sample_rate", Hr = "sentry.op", Wr = "sentry.origin", In = "sentry.profile_id", Tn = "sentry.exclusive_time", Gr = 0, qr = 1, zr = "_sentryScope", Yr = "_sentryIsolationScope";
function Xr(e) {
  if (e) {
    if (typeof e == "object" && "deref" in e && typeof e.deref == "function")
      try {
        return e.deref();
      } catch {
        return;
      }
    return e;
  }
}
function wn(e) {
  const t = e;
  return { scope: t[zr], isolationScope: Xr(t[Yr]) };
}
const Kr = "sentry-", Vr = /^sentry-/;
function Jr(e) {
  const t = Zr(e);
  if (!t)
    return;
  const n = Object.entries(t).reduce((r, [s, o]) => {
    if (s.match(Vr)) {
      const i = s.slice(Kr.length);
      r[i] = o;
    }
    return r;
  }, {});
  if (Object.keys(n).length > 0)
    return n;
}
function Zr(e) {
  if (!(!e || !O(e) && !Array.isArray(e)))
    return Array.isArray(e) ? e.reduce((t, n) => {
      const r = Rt(n);
      return Object.entries(r).forEach(([s, o]) => {
        t[s] = o;
      }), t;
    }, {}) : Rt(e);
}
function Rt(e) {
  return e.split(",").map((t) => {
    const n = t.indexOf("=");
    if (n === -1)
      return [];
    const r = t.slice(0, n), s = t.slice(n + 1);
    return [r, s].map((o) => {
      try {
        return decodeURIComponent(o.trim());
      } catch {
        return;
      }
    });
  }).reduce((t, [n, r]) => (n && r && (t[n] = r), t), {});
}
const Qr = /^o(\d+)\./, es = /^(?:(\w+):)\/\/(?:(\w+)(?::(\w+)?)?@)([\w.-]+)(?::(\d+))?\/(.+)/;
function ts(e) {
  return e === "http" || e === "https";
}
function se(e, t = false) {
  const { host: n, path: r, pass: s, port: o, projectId: i, protocol: a, publicKey: c } = e;
  return `${a}://${c}${t && s ? `:${s}` : ""}@${n}${o ? `:${o}` : ""}/${r && `${r}/`}${i}`;
}
function ns(e) {
  const t = es.exec(e);
  if (!t) {
    z(() => {
      console.error(`Invalid Sentry Dsn: ${e}`);
    });
    return;
  }
  const [n, r, s = "", o = "", i = "", a = ""] = t.slice(1);
  let c = "", u = a;
  const f = u.split("/");
  if (f.length > 1 && (c = f.slice(0, -1).join("/"), u = f.pop()), u) {
    const l = u.match(/^\d+/);
    l && (u = l[0]);
  }
  return vn({ host: o, pass: s, path: c, projectId: u, port: i, protocol: n, publicKey: r });
}
function vn(e) {
  return { protocol: e.protocol, publicKey: e.publicKey || "", pass: e.pass || "", host: e.host, port: e.port || "", path: e.path || "", projectId: e.projectId };
}
function rs(e) {
  if (!h)
    return true;
  const { port: t, projectId: n, protocol: r } = e;
  return ["protocol", "publicKey", "host", "projectId"].find((i) => e[i] ? false : (p.error(`Invalid Sentry Dsn: ${i} missing`), true)) ? false : n.match(/^\d+$/) ? ts(r) ? t && isNaN(parseInt(t, 10)) ? (p.error(`Invalid Sentry Dsn: Invalid port ${t}`), false) : true : (p.error(`Invalid Sentry Dsn: Invalid protocol ${r}`), false) : (p.error(`Invalid Sentry Dsn: Invalid projectId ${n}`), false);
}
function ss(e) {
  var _a3;
  return (_a3 = e.match(Qr)) == null ? void 0 : _a3[1];
}
function os(e) {
  const t = e.getOptions(), { host: n } = e.getDsn() || {};
  let r;
  return t.orgId ? r = String(t.orgId) : n && (r = ss(n)), r;
}
function is(e) {
  const t = typeof e == "string" ? ns(e) : vn(e);
  if (!(!t || !rs(t)))
    return t;
}
function as(e) {
  if (typeof e == "boolean")
    return Number(e);
  const t = typeof e == "string" ? parseFloat(e) : e;
  if (!(typeof t != "number" || isNaN(t) || t < 0 || t > 1))
    return t;
}
const kn = 1;
let xt = false;
function cs(e) {
  const { spanId: t, traceId: n, isRemote: r } = e.spanContext(), s = r ? t : rt(e).parent_span_id, o = wn(e).scope, i = r ? (o == null ? void 0 : o.getPropagationContext().propagationSpanId) || bn() : t;
  return { parent_span_id: s, span_id: i, trace_id: n };
}
function us(e) {
  if (e && e.length > 0)
    return e.map(({ context: { spanId: t, traceId: n, traceFlags: r, ...s }, attributes: o }) => ({ span_id: t, trace_id: n, sampled: r === kn, attributes: o, ...s }));
}
function Nt(e) {
  return typeof e == "number" ? Pt(e) : Array.isArray(e) ? e[0] + e[1] / 1e9 : e instanceof Date ? Pt(e.getTime()) : R();
}
function Pt(e) {
  return e > 9999999999 ? e / 1e3 : e;
}
function rt(e) {
  var _a3;
  if (ls(e))
    return e.getSpanJSON();
  const { spanId: t, traceId: n } = e.spanContext();
  if (fs(e)) {
    const { attributes: r, startTime: s, name: o, endTime: i, status: a, links: c } = e, u = "parentSpanId" in e ? e.parentSpanId : "parentSpanContext" in e ? (_a3 = e.parentSpanContext) == null ? void 0 : _a3.spanId : void 0;
    return { span_id: t, trace_id: n, data: r, description: o, parent_span_id: u, start_timestamp: Nt(s), timestamp: Nt(i) || void 0, status: ps(a), op: r[Hr], origin: r[Wr], links: us(c) };
  }
  return { span_id: t, trace_id: n, start_timestamp: 0, data: {} };
}
function fs(e) {
  const t = e;
  return !!t.attributes && !!t.startTime && !!t.name && !!t.endTime && !!t.status;
}
function ls(e) {
  return typeof e.getSpanJSON == "function";
}
function ds(e) {
  const { traceFlags: t } = e.spanContext();
  return t === kn;
}
function ps(e) {
  if (!(!e || e.code === Gr))
    return e.code === qr ? "ok" : e.message || "internal_error";
}
const hs = "_sentryRootSpan";
function On(e) {
  return e[hs] || e;
}
function Dt() {
  xt || (z(() => {
    console.warn("[Sentry] Returning null from `beforeSendSpan` is disallowed. To drop certain spans, configure the respective integrations directly or use `ignoreSpans`.");
  }), xt = true);
}
function ms(e) {
  var _a3;
  if (typeof __SENTRY_TRACING__ == "boolean" && !__SENTRY_TRACING__)
    return false;
  const t = e || ((_a3 = b()) == null ? void 0 : _a3.getOptions());
  return !!t && (t.tracesSampleRate != null || !!t.tracesSampler);
}
function Ct(e) {
  p.log(`Ignoring span ${e.op} - ${e.description} because it matches \`ignoreSpans\`.`);
}
function At(e, t) {
  if (!(t == null ? void 0 : t.length) || !e.description)
    return false;
  for (const n of t) {
    if (_s(n)) {
      if (fe(e.description, n))
        return h && Ct(e), true;
      continue;
    }
    if (!n.name && !n.op)
      continue;
    const r = n.name ? fe(e.description, n.name) : true, s = n.op ? e.op && fe(e.op, n.op) : true;
    if (r && s)
      return h && Ct(e), true;
  }
  return false;
}
function gs(e, t) {
  const n = t.parent_span_id, r = t.span_id;
  if (n)
    for (const s of e)
      s.parent_span_id === r && (s.parent_span_id = n);
}
function _s(e) {
  return typeof e == "string" || e instanceof RegExp;
}
const st = "production", ys = "_frozenDsc";
function Rn(e, t) {
  const n = t.getOptions(), { publicKey: r } = t.getDsn() || {}, s = { environment: n.environment || st, release: n.release, public_key: r, trace_id: e, org_id: os(t) };
  return t.emit("createDsc", s), s;
}
function Es(e, t) {
  const n = t.getPropagationContext();
  return n.dsc || Rn(n.traceId, e);
}
function Ss(e) {
  var _a3;
  const t = b();
  if (!t)
    return {};
  const n = On(e), r = rt(n), s = r.data, o = n.spanContext().traceState, i = (o == null ? void 0 : o.get("sentry.sample_rate")) ?? s[Br] ?? s[jr];
  function a(_) {
    return (typeof i == "number" || typeof i == "string") && (_.sample_rate = `${i}`), _;
  }
  const c = n[ys];
  if (c)
    return a(c);
  const u = o == null ? void 0 : o.get("sentry.dsc"), f = u && Jr(u);
  if (f)
    return a(f);
  const l = Rn(e.spanContext().traceId, t), m = s[Ur], d = r.description;
  return m !== "url" && d && (l.transaction = d), ms() && (l.sampled = String(ds(n)), l.sample_rand = (o == null ? void 0 : o.get("sentry.sample_rand")) ?? ((_a3 = wn(n).scope) == null ? void 0 : _a3.getPropagationContext().sampleRand.toString())), a(l), t.emit("createDsc", l, n), l;
}
function k(e, t = 100, n = 1 / 0) {
  try {
    return Me("", e, t, n);
  } catch (r) {
    return { ERROR: `**non-serializable** (${r})` };
  }
}
function xn(e, t = 3, n = 100 * 1024) {
  const r = k(e, t);
  return ws(r) > n ? xn(e, t - 1, n) : r;
}
function Me(e, t, n = 1 / 0, r = 1 / 0, s = vs()) {
  const [o, i] = s;
  if (t == null || ["boolean", "string"].includes(typeof t) || typeof t == "number" && Number.isFinite(t))
    return t;
  const a = bs(e, t);
  if (!a.startsWith("[object "))
    return a;
  if (t.__sentry_skip_normalization__)
    return t;
  const c = typeof t.__sentry_override_normalization_depth__ == "number" ? t.__sentry_override_normalization_depth__ : n;
  if (c === 0)
    return a.replace("object ", "");
  if (o(t))
    return "[Circular ~]";
  const u = t;
  if (u && typeof u.toJSON == "function")
    try {
      const d = u.toJSON();
      return Me("", d, c - 1, r, s);
    } catch {
    }
  const f = Array.isArray(t) ? [] : {};
  let l = 0;
  const m = yn(t);
  for (const d in m) {
    if (!Object.prototype.hasOwnProperty.call(m, d))
      continue;
    if (l >= r) {
      f[d] = "[MaxProperties ~]";
      break;
    }
    const _ = m[d];
    f[d] = Me(d, _, c - 1, r, s), l++;
  }
  return i(t), f;
}
function bs(e, t) {
  try {
    if (e === "domain" && t && typeof t == "object" && t._events)
      return "[Domain]";
    if (e === "domainEmitter")
      return "[DomainEmitter]";
    if (typeof global < "u" && t === global)
      return "[Global]";
    if (typeof window < "u" && t === window)
      return "[Window]";
    if (typeof document < "u" && t === document)
      return "[Document]";
    if (mn(t))
      return "[VueViewModel]";
    if (gr(t))
      return "[SyntheticEvent]";
    if (typeof t == "number" && !Number.isFinite(t))
      return `[${t}]`;
    if (typeof t == "function")
      return `[Function: ${N(t)}]`;
    if (typeof t == "symbol")
      return `[${String(t)}]`;
    if (typeof t == "bigint")
      return `[BigInt: ${String(t)}]`;
    const n = Is(t);
    return /^HTML(\w*)Element$/.test(n) ? `[HTMLElement: ${n}]` : `[object ${n}]`;
  } catch (n) {
    return `**non-serializable** (${n})`;
  }
}
function Is(e) {
  const t = Object.getPrototypeOf(e);
  return (t == null ? void 0 : t.constructor) ? t.constructor.name : "null prototype";
}
function Ts(e) {
  return ~-encodeURI(e).split(/%..|./).length;
}
function ws(e) {
  return Ts(JSON.stringify(e));
}
function vs() {
  const e = /* @__PURE__ */ new WeakSet();
  function t(r) {
    return e.has(r) ? true : (e.add(r), false);
  }
  function n(r) {
    e.delete(r);
  }
  return [t, n];
}
function X(e, t = []) {
  return [e, t];
}
function ks(e, t) {
  const [n, r] = e;
  return [n, [...r, t]];
}
function Lt(e, t) {
  const n = e[1];
  for (const r of n) {
    const s = r[0].type;
    if (t(r, s))
      return true;
  }
  return false;
}
function Fe(e) {
  const t = _e(g);
  return t.encodePolyfill ? t.encodePolyfill(e) : new TextEncoder().encode(e);
}
function Os(e) {
  const [t, n] = e;
  let r = JSON.stringify(t);
  function s(o) {
    typeof r == "string" ? r = typeof o == "string" ? r + o : [Fe(r), o] : r.push(typeof o == "string" ? Fe(o) : o);
  }
  for (const o of n) {
    const [i, a] = o;
    if (s(`
${JSON.stringify(i)}
`), typeof a == "string" || a instanceof Uint8Array)
      s(a);
    else {
      let c;
      try {
        c = JSON.stringify(a);
      } catch {
        c = JSON.stringify(k(a));
      }
      s(c);
    }
  }
  return typeof r == "string" ? r : Rs(r);
}
function Rs(e) {
  const t = e.reduce((s, o) => s + o.length, 0), n = new Uint8Array(t);
  let r = 0;
  for (const s of e)
    n.set(s, r), r += s.length;
  return n;
}
function xs(e) {
  const t = typeof e.data == "string" ? Fe(e.data) : e.data;
  return [{ type: "attachment", length: t.length, filename: e.filename, content_type: e.contentType, attachment_type: e.attachmentType }, t];
}
const Ns = { session: "session", sessions: "session", attachment: "attachment", transaction: "transaction", event: "error", client_report: "internal", user_report: "default", profile: "profile", profile_chunk: "profile", replay_event: "replay", replay_recording: "replay", check_in: "monitor", feedback: "feedback", span: "span", raw_security: "security", log: "log_item", metric: "metric", trace_metric: "metric" };
function Mt(e) {
  return Ns[e];
}
function Nn(e) {
  if (!(e == null ? void 0 : e.sdk))
    return;
  const { name: t, version: n } = e.sdk;
  return { name: t, version: n };
}
function Ps(e, t, n, r) {
  var _a3;
  const s = (_a3 = e.sdkProcessingMetadata) == null ? void 0 : _a3.dynamicSamplingContext;
  return { event_id: e.event_id, sent_at: (/* @__PURE__ */ new Date()).toISOString(), ...t && { sdk: t }, ...!!n && r && { dsn: se(r) }, ...s && { trace: s } };
}
function Ds(e, t) {
  var _a3, _b2, _c2, _d;
  if (!t)
    return e;
  const n = e.sdk || {};
  return e.sdk = { ...n, name: n.name || t.name, version: n.version || t.version, integrations: [...((_a3 = e.sdk) == null ? void 0 : _a3.integrations) || [], ...t.integrations || []], packages: [...((_b2 = e.sdk) == null ? void 0 : _b2.packages) || [], ...t.packages || []], settings: ((_c2 = e.sdk) == null ? void 0 : _c2.settings) || t.settings ? { ...(_d = e.sdk) == null ? void 0 : _d.settings, ...t.settings } : void 0 }, e;
}
function Cs(e, t, n, r) {
  const s = Nn(n), o = { sent_at: (/* @__PURE__ */ new Date()).toISOString(), ...s && { sdk: s }, ...!!r && t && { dsn: se(t) } }, i = "aggregates" in e ? [{ type: "sessions" }, e] : [{ type: "session" }, e.toJSON()];
  return X(o, [i]);
}
function As(e, t, n, r) {
  const s = Nn(n), o = e.type && e.type !== "replay_event" ? e.type : "event";
  Ds(e, n == null ? void 0 : n.sdk);
  const i = Ps(e, s, r, t);
  return delete e.sdkProcessingMetadata, X(i, [[{ type: o }, e]]);
}
const Ne = 0, Ft = 1, $t = 2;
function be(e) {
  return new Z((t) => {
    t(e);
  });
}
function ot(e) {
  return new Z((t, n) => {
    n(e);
  });
}
class Z {
  constructor(t) {
    this._state = Ne, this._handlers = [], this._runExecutor(t);
  }
  then(t, n) {
    return new Z((r, s) => {
      this._handlers.push([false, (o) => {
        if (!t)
          r(o);
        else
          try {
            r(t(o));
          } catch (i) {
            s(i);
          }
      }, (o) => {
        if (!n)
          s(o);
        else
          try {
            r(n(o));
          } catch (i) {
            s(i);
          }
      }]), this._executeHandlers();
    });
  }
  catch(t) {
    return this.then((n) => n, t);
  }
  finally(t) {
    return new Z((n, r) => {
      let s, o;
      return this.then((i) => {
        o = false, s = i, t && t();
      }, (i) => {
        o = true, s = i, t && t();
      }).then(() => {
        if (o) {
          r(s);
          return;
        }
        n(s);
      });
    });
  }
  _executeHandlers() {
    if (this._state === Ne)
      return;
    const t = this._handlers.slice();
    this._handlers = [], t.forEach((n) => {
      n[0] || (this._state === Ft && n[1](this._value), this._state === $t && n[2](this._value), n[0] = true);
    });
  }
  _runExecutor(t) {
    const n = (o, i) => {
      if (this._state === Ne) {
        if (ee(i)) {
          i.then(r, s);
          return;
        }
        this._state = o, this._value = i, this._executeHandlers();
      }
    }, r = (o) => {
      n(Ft, o);
    }, s = (o) => {
      n($t, o);
    };
    try {
      t(r, s);
    } catch (o) {
      s(o);
    }
  }
}
function Ls(e, t, n, r = 0) {
  try {
    const s = $e(t, n, e, r);
    return ee(s) ? s : be(s);
  } catch (s) {
    return ot(s);
  }
}
function $e(e, t, n, r) {
  const s = n[r];
  if (!e || !s)
    return e;
  const o = s({ ...e }, t);
  return h && o === null && p.log(`Event processor "${s.id || "?"}" dropped event`), ee(o) ? o.then((i) => $e(i, t, n, r + 1)) : $e(o, t, n, r + 1);
}
function Ms(e, t) {
  const { fingerprint: n, span: r, breadcrumbs: s, sdkProcessingMetadata: o } = t;
  Fs(e, t), r && Bs(e, r), js(e, n), $s(e, s), Us(e, o);
}
function Ut(e, t) {
  const { extra: n, tags: r, user: s, contexts: o, level: i, sdkProcessingMetadata: a, breadcrumbs: c, fingerprint: u, eventProcessors: f, attachments: l, propagationContext: m, transactionName: d, span: _ } = t;
  ie(e, "extra", n), ie(e, "tags", r), ie(e, "user", s), ie(e, "contexts", o), e.sdkProcessingMetadata = ne(e.sdkProcessingMetadata, a, 2), i && (e.level = i), d && (e.transactionName = d), _ && (e.span = _), c.length && (e.breadcrumbs = [...e.breadcrumbs, ...c]), u.length && (e.fingerprint = [...e.fingerprint, ...u]), f.length && (e.eventProcessors = [...e.eventProcessors, ...f]), l.length && (e.attachments = [...e.attachments, ...l]), e.propagationContext = { ...e.propagationContext, ...m };
}
function ie(e, t, n) {
  e[t] = ne(e[t], n, 1);
}
function Fs(e, t) {
  const { extra: n, tags: r, user: s, contexts: o, level: i, transactionName: a } = t;
  Object.keys(n).length && (e.extra = { ...n, ...e.extra }), Object.keys(r).length && (e.tags = { ...r, ...e.tags }), Object.keys(s).length && (e.user = { ...s, ...e.user }), Object.keys(o).length && (e.contexts = { ...o, ...e.contexts }), i && (e.level = i), a && e.type !== "transaction" && (e.transaction = a);
}
function $s(e, t) {
  const n = [...e.breadcrumbs || [], ...t];
  e.breadcrumbs = n.length ? n : void 0;
}
function Us(e, t) {
  e.sdkProcessingMetadata = { ...e.sdkProcessingMetadata, ...t };
}
function Bs(e, t) {
  e.contexts = { trace: cs(t), ...e.contexts }, e.sdkProcessingMetadata = { dynamicSamplingContext: Ss(t), ...e.sdkProcessingMetadata };
  const n = On(t), r = rt(n).description;
  r && !e.transaction && e.type === "transaction" && (e.transaction = r);
}
function js(e, t) {
  e.fingerprint = e.fingerprint ? Array.isArray(e.fingerprint) ? e.fingerprint : [e.fingerprint] : [], t && (e.fingerprint = e.fingerprint.concat(t)), e.fingerprint.length || delete e.fingerprint;
}
let C, Bt, jt, x;
function Hs(e) {
  const t = g._sentryDebugIds, n = g._debugIds;
  if (!t && !n)
    return {};
  const r = t ? Object.keys(t) : [], s = n ? Object.keys(n) : [];
  if (x && r.length === Bt && s.length === jt)
    return x;
  Bt = r.length, jt = s.length, x = {}, C || (C = {});
  const o = (i, a) => {
    var _a3;
    for (const c of i) {
      const u = a[c], f = C == null ? void 0 : C[c];
      if (f && x && u)
        x[f[0]] = u, C && (C[c] = [f[0], u]);
      else if (u) {
        const l = e(c);
        for (let m = l.length - 1; m >= 0; m--) {
          const _ = (_a3 = l[m]) == null ? void 0 : _a3.filename;
          if (_ && x && C) {
            x[_] = u, C[c] = [_, u];
            break;
          }
        }
      }
    }
  };
  return t && o(r, t), n && o(s, n), x;
}
function Ws(e, t, n, r, s, o) {
  const { normalizeDepth: i = 3, normalizeMaxBreadth: a = 1e3 } = e, c = { ...t, event_id: t.event_id || n.event_id || T(), timestamp: t.timestamp || te() }, u = n.integrations || e.integrations.map((E) => E.name);
  Gs(c, e), Ys(c, u), s && s.emit("applyFrameMetadata", t), t.type === void 0 && qs(c, e.stackParser);
  const f = Ks(r, n.captureContext);
  n.mechanism && j(c, n.mechanism);
  const l = s ? s.getEventProcessors() : [], m = Mr().getScopeData();
  if (o) {
    const E = o.getScopeData();
    Ut(m, E);
  }
  if (f) {
    const E = f.getScopeData();
    Ut(m, E);
  }
  const d = [...n.attachments || [], ...m.attachments];
  d.length && (n.attachments = d), Ms(c, m);
  const _ = [...l, ...m.eventProcessors];
  return Ls(_, c, n).then((E) => (E && zs(E), typeof i == "number" && i > 0 ? Xs(E, i, a) : E));
}
function Gs(e, t) {
  const { environment: n, release: r, dist: s, maxValueLength: o } = t;
  e.environment = e.environment || n || st, !e.release && r && (e.release = r), !e.dist && s && (e.dist = s);
  const i = e.request;
  (i == null ? void 0 : i.url) && (i.url = o ? he(i.url, o) : i.url);
}
function qs(e, t) {
  var _a3, _b2;
  const n = Hs(t);
  (_b2 = (_a3 = e.exception) == null ? void 0 : _a3.values) == null ? void 0 : _b2.forEach((r) => {
    var _a4, _b3;
    (_b3 = (_a4 = r.stacktrace) == null ? void 0 : _a4.frames) == null ? void 0 : _b3.forEach((s) => {
      s.filename && (s.debug_id = n[s.filename]);
    });
  });
}
function zs(e) {
  var _a3, _b2;
  const t = {};
  if ((_b2 = (_a3 = e.exception) == null ? void 0 : _a3.values) == null ? void 0 : _b2.forEach((r) => {
    var _a4, _b3;
    (_b3 = (_a4 = r.stacktrace) == null ? void 0 : _a4.frames) == null ? void 0 : _b3.forEach((s) => {
      s.debug_id && (s.abs_path ? t[s.abs_path] = s.debug_id : s.filename && (t[s.filename] = s.debug_id), delete s.debug_id);
    });
  }), Object.keys(t).length === 0)
    return;
  e.debug_meta = e.debug_meta || {}, e.debug_meta.images = e.debug_meta.images || [];
  const n = e.debug_meta.images;
  Object.entries(t).forEach(([r, s]) => {
    n.push({ type: "sourcemap", code_file: r, debug_id: s });
  });
}
function Ys(e, t) {
  t.length > 0 && (e.sdk = e.sdk || {}, e.sdk.integrations = [...e.sdk.integrations || [], ...t]);
}
function Xs(e, t, n) {
  var _a3, _b2;
  if (!e)
    return null;
  const r = { ...e, ...e.breadcrumbs && { breadcrumbs: e.breadcrumbs.map((s) => ({ ...s, ...s.data && { data: k(s.data, t, n) } })) }, ...e.user && { user: k(e.user, t, n) }, ...e.contexts && { contexts: k(e.contexts, t, n) }, ...e.extra && { extra: k(e.extra, t, n) } };
  return ((_a3 = e.contexts) == null ? void 0 : _a3.trace) && r.contexts && (r.contexts.trace = e.contexts.trace, e.contexts.trace.data && (r.contexts.trace.data = k(e.contexts.trace.data, t, n))), e.spans && (r.spans = e.spans.map((s) => ({ ...s, ...s.data && { data: k(s.data, t, n) } }))), ((_b2 = e.contexts) == null ? void 0 : _b2.flags) && r.contexts && (r.contexts.flags = k(e.contexts.flags, 3, n)), r;
}
function Ks(e, t) {
  if (!t)
    return e;
  const n = e ? e.clone() : new v();
  return n.update(t), n;
}
function Vs(e) {
  if (e)
    return Js(e) ? { captureContext: e } : Qs(e) ? { captureContext: e } : e;
}
function Js(e) {
  return e instanceof v || typeof e == "function";
}
const Zs = ["user", "level", "extra", "contexts", "tags", "fingerprint", "propagationContext"];
function Qs(e) {
  return Object.keys(e).some((t) => Zs.includes(t));
}
function it(e, t) {
  return D().captureException(e, Vs(t));
}
function Pn(e, t) {
  return D().captureEvent(e, t);
}
function Ht(e) {
  const t = re(), n = D(), { userAgent: r } = g.navigator || {}, s = kr({ user: n.getUser() || t.getUser(), ...r && { userAgent: r }, ...e }), o = t.getSession();
  return (o == null ? void 0 : o.status) === "ok" && H(o, { status: "exited" }), Dn(), t.setSession(s), s;
}
function Dn() {
  const e = re(), n = D().getSession() || e.getSession();
  n && Or(n), Cn(), e.setSession();
}
function Cn() {
  const e = re(), t = b(), n = e.getSession();
  n && t && t.captureSession(n);
}
function Wt(e = false) {
  if (e) {
    Dn();
    return;
  }
  Cn();
}
const eo = "7";
function to(e) {
  const t = e.protocol ? `${e.protocol}:` : "", n = e.port ? `:${e.port}` : "";
  return `${t}//${e.host}${n}${e.path ? `/${e.path}` : ""}/api/`;
}
function no(e) {
  return `${to(e)}${e.projectId}/envelope/`;
}
function ro(e, t) {
  const n = { sentry_version: eo };
  return e.publicKey && (n.sentry_key = e.publicKey), t && (n.sentry_client = `${t.name}/${t.version}`), new URLSearchParams(n).toString();
}
function so(e, t, n) {
  return t || `${no(e)}?${ro(e, n)}`;
}
const Gt = [];
function oo(e) {
  const t = {};
  return e.forEach((n) => {
    const { name: r } = n, s = t[r];
    s && !s.isDefaultInstance && n.isDefaultInstance || (t[r] = n);
  }), Object.values(t);
}
function io(e) {
  const t = e.defaultIntegrations || [], n = e.integrations;
  t.forEach((s) => {
    s.isDefaultInstance = true;
  });
  let r;
  if (Array.isArray(n))
    r = [...t, ...n];
  else if (typeof n == "function") {
    const s = n(t);
    r = Array.isArray(s) ? s : [s];
  } else
    r = t;
  return oo(r);
}
function ao(e, t) {
  const n = {};
  return t.forEach((r) => {
    r && An(e, r, n);
  }), n;
}
function qt(e, t) {
  for (const n of t)
    (n == null ? void 0 : n.afterAllSetup) && n.afterAllSetup(e);
}
function An(e, t, n) {
  if (n[t.name]) {
    h && p.log(`Integration skipped because it was already installed: ${t.name}`);
    return;
  }
  if (n[t.name] = t, Gt.indexOf(t.name) === -1 && typeof t.setupOnce == "function" && (t.setupOnce(), Gt.push(t.name)), t.setup && typeof t.setup == "function" && t.setup(e), typeof t.preprocessEvent == "function") {
    const r = t.preprocessEvent.bind(t);
    e.on("preprocessEvent", (s, o) => r(s, o, e));
  }
  if (typeof t.processEvent == "function") {
    const r = t.processEvent.bind(t), s = Object.assign((o, i) => r(o, i, e), { id: t.name });
    e.addEventProcessor(s);
  }
  h && p.log(`Integration installed: ${t.name}`);
}
function co(e) {
  return [{ type: "log", item_count: e.length, content_type: "application/vnd.sentry.items.log+json" }, { items: e }];
}
function uo(e, t, n, r) {
  const s = {};
  return (t == null ? void 0 : t.sdk) && (s.sdk = { name: t.sdk.name, version: t.sdk.version }), n && r && (s.dsn = se(r)), X(s, [co(e)]);
}
function Ln(e, t) {
  const n = t ?? fo(e) ?? [];
  if (n.length === 0)
    return;
  const r = e.getOptions(), s = uo(n, r._metadata, r.tunnel, e.getDsn());
  Mn().set(e, []), e.emit("flushLogs"), e.sendEnvelope(s);
}
function fo(e) {
  return Mn().get(e);
}
function Mn() {
  return q("clientToLogBufferMap", () => /* @__PURE__ */ new WeakMap());
}
function lo(e) {
  return [{ type: "trace_metric", item_count: e.length, content_type: "application/vnd.sentry.items.trace-metric+json" }, { items: e }];
}
function po(e, t, n, r) {
  const s = {};
  return (t == null ? void 0 : t.sdk) && (s.sdk = { name: t.sdk.name, version: t.sdk.version }), n && r && (s.dsn = se(r)), X(s, [lo(e)]);
}
function Fn(e, t) {
  const n = t ?? ho(e) ?? [];
  if (n.length === 0)
    return;
  const r = e.getOptions(), s = po(n, r._metadata, r.tunnel, e.getDsn());
  $n().set(e, []), e.emit("flushMetrics"), e.sendEnvelope(s);
}
function ho(e) {
  return $n().get(e);
}
function $n() {
  return q("clientToMetricBufferMap", () => /* @__PURE__ */ new WeakMap());
}
function mo(e, t, n) {
  const r = [{ type: "client_report" }, { timestamp: n || te(), discarded_events: e }];
  return X(t ? { dsn: t } : {}, [r]);
}
function Un(e) {
  const t = [];
  e.message && t.push(e.message);
  try {
    const n = e.exception.values[e.exception.values.length - 1];
    (n == null ? void 0 : n.value) && (t.push(n.value), n.type && t.push(`${n.type}: ${n.value}`));
  } catch {
  }
  return t;
}
function go(e) {
  var _a3;
  const { trace_id: t, parent_span_id: n, span_id: r, status: s, origin: o, data: i, op: a } = ((_a3 = e.contexts) == null ? void 0 : _a3.trace) ?? {};
  return { data: i ?? {}, description: e.transaction, op: a, parent_span_id: n, span_id: r ?? "", start_timestamp: e.start_timestamp ?? 0, status: s, timestamp: e.timestamp, trace_id: t ?? "", origin: o, profile_id: i == null ? void 0 : i[In], exclusive_time: i == null ? void 0 : i[Tn], measurements: e.measurements, is_segment: true };
}
function _o(e) {
  return { type: "transaction", timestamp: e.timestamp, start_timestamp: e.start_timestamp, transaction: e.description, contexts: { trace: { trace_id: e.trace_id, span_id: e.span_id, parent_span_id: e.parent_span_id, op: e.op, status: e.status, origin: e.origin, data: { ...e.data, ...e.profile_id && { [In]: e.profile_id }, ...e.exclusive_time && { [Tn]: e.exclusive_time } } } }, measurements: e.measurements };
}
const zt = "Not capturing exception because it's already been captured.", Yt = "Discarded session because of missing or non-string release", Bn = Symbol.for("SentryInternalError"), jn = Symbol.for("SentryDoNotSendEventError"), yo = 5e3;
function le(e) {
  return { message: e, [Bn]: true };
}
function Pe(e) {
  return { message: e, [jn]: true };
}
function Xt(e) {
  return !!e && typeof e == "object" && Bn in e;
}
function Kt(e) {
  return !!e && typeof e == "object" && jn in e;
}
function Vt(e, t, n, r, s) {
  let o = 0, i;
  e.on(n, () => {
    o = 0, clearTimeout(i);
  }), e.on(t, (a) => {
    o += r(a), o >= 8e5 ? s(e) : (clearTimeout(i), i = setTimeout(() => {
      s(e);
    }, yo));
  }), e.on("flush", () => {
    s(e);
  });
}
class Eo {
  constructor(t) {
    var _a3;
    if (this._options = t, this._integrations = {}, this._numProcessing = 0, this._outcomes = {}, this._hooks = {}, this._eventProcessors = [], t.dsn ? this._dsn = is(t.dsn) : h && p.warn("No DSN provided, client will not send events."), this._dsn) {
      const n = so(this._dsn, t.tunnel, t._metadata ? t._metadata.sdk : void 0);
      this._transport = t.transport({ tunnel: this._options.tunnel, recordDroppedEvent: this.recordDroppedEvent.bind(this), ...t.transportOptions, url: n });
    }
    this._options.enableLogs && Vt(this, "afterCaptureLog", "flushLogs", To, Ln), ((_a3 = this._options._experiments) == null ? void 0 : _a3.enableMetrics) && Vt(this, "afterCaptureMetric", "flushMetrics", Io, Fn);
  }
  captureException(t, n, r) {
    const s = T();
    if (It(t))
      return h && p.log(zt), s;
    const o = { event_id: s, ...n };
    return this._process(this.eventFromException(t, o).then((i) => this._captureEvent(i, o, r))), o.event_id;
  }
  captureMessage(t, n, r, s) {
    const o = { event_id: T(), ...r }, i = Ze(t) ? t : String(t), a = ye(t) ? this.eventFromMessage(i, n, o) : this.eventFromException(t, o);
    return this._process(a.then((c) => this._captureEvent(c, o, s))), o.event_id;
  }
  captureEvent(t, n, r) {
    const s = T();
    if ((n == null ? void 0 : n.originalException) && It(n.originalException))
      return h && p.log(zt), s;
    const o = { event_id: s, ...n }, i = t.sdkProcessingMetadata || {}, a = i.capturedSpanScope, c = i.capturedSpanIsolationScope;
    return this._process(this._captureEvent(t, o, a || r, c)), o.event_id;
  }
  captureSession(t) {
    this.sendSession(t), H(t, { init: false });
  }
  getDsn() {
    return this._dsn;
  }
  getOptions() {
    return this._options;
  }
  getSdkMetadata() {
    return this._options._metadata;
  }
  getTransport() {
    return this._transport;
  }
  async flush(t) {
    const n = this._transport;
    if (!n)
      return true;
    this.emit("flush");
    const r = await this._isClientDoneProcessing(t), s = await n.flush(t);
    return r && s;
  }
  async close(t) {
    const n = await this.flush(t);
    return this.getOptions().enabled = false, this.emit("close"), n;
  }
  getEventProcessors() {
    return this._eventProcessors;
  }
  addEventProcessor(t) {
    this._eventProcessors.push(t);
  }
  init() {
    (this._isEnabled() || this._options.integrations.some(({ name: t }) => t.startsWith("Spotlight"))) && this._setupIntegrations();
  }
  getIntegrationByName(t) {
    return this._integrations[t];
  }
  addIntegration(t) {
    const n = this._integrations[t.name];
    An(this, t, this._integrations), n || qt(this, [t]);
  }
  sendEvent(t, n = {}) {
    this.emit("beforeSendEvent", t, n);
    let r = As(t, this._dsn, this._options._metadata, this._options.tunnel);
    for (const s of n.attachments || [])
      r = ks(r, xs(s));
    this.sendEnvelope(r).then((s) => this.emit("afterSendEvent", t, s));
  }
  sendSession(t) {
    const { release: n, environment: r = st } = this._options;
    if ("aggregates" in t) {
      const o = t.attrs || {};
      if (!o.release && !n) {
        h && p.warn(Yt);
        return;
      }
      o.release = o.release || n, o.environment = o.environment || r, t.attrs = o;
    } else {
      if (!t.release && !n) {
        h && p.warn(Yt);
        return;
      }
      t.release = t.release || n, t.environment = t.environment || r;
    }
    this.emit("beforeSendSession", t);
    const s = Cs(t, this._dsn, this._options._metadata, this._options.tunnel);
    this.sendEnvelope(s);
  }
  recordDroppedEvent(t, n, r = 1) {
    if (this._options.sendClientReports) {
      const s = `${t}:${n}`;
      h && p.log(`Recording outcome: "${s}"${r > 1 ? ` (${r} times)` : ""}`), this._outcomes[s] = (this._outcomes[s] || 0) + r;
    }
  }
  on(t, n) {
    const r = this._hooks[t] = this._hooks[t] || /* @__PURE__ */ new Set(), s = (...o) => n(...o);
    return r.add(s), () => {
      r.delete(s);
    };
  }
  emit(t, ...n) {
    const r = this._hooks[t];
    r && r.forEach((s) => s(...n));
  }
  async sendEnvelope(t) {
    if (this.emit("beforeEnvelope", t), this._isEnabled() && this._transport)
      try {
        return await this._transport.send(t);
      } catch (n) {
        return h && p.error("Error while sending envelope:", n), {};
      }
    return h && p.error("Transport disabled"), {};
  }
  _setupIntegrations() {
    const { integrations: t } = this._options;
    this._integrations = ao(this, t), qt(this, t);
  }
  _updateSessionFromEvent(t, n) {
    var _a3, _b2;
    let r = n.level === "fatal", s = false;
    const o = (_a3 = n.exception) == null ? void 0 : _a3.values;
    if (o) {
      s = true;
      for (const c of o)
        if (((_b2 = c.mechanism) == null ? void 0 : _b2.handled) === false) {
          r = true;
          break;
        }
    }
    const i = t.status === "ok";
    (i && t.errors === 0 || i && r) && (H(t, { ...r && { status: "crashed" }, errors: t.errors || Number(s || r) }), this.captureSession(t));
  }
  async _isClientDoneProcessing(t) {
    let n = 0;
    for (; !t || n < t; ) {
      if (await new Promise((r) => setTimeout(r, 1)), !this._numProcessing)
        return true;
      n++;
    }
    return false;
  }
  _isEnabled() {
    return this.getOptions().enabled !== false && this._transport !== void 0;
  }
  _prepareEvent(t, n, r, s) {
    const o = this.getOptions(), i = Object.keys(this._integrations);
    return !n.integrations && (i == null ? void 0 : i.length) && (n.integrations = i), this.emit("preprocessEvent", t, n), t.type || s.setLastEventId(t.event_id || n.event_id), Ws(o, t, n, r, this, s).then((a) => {
      if (a === null)
        return a;
      this.emit("postprocessEvent", a, n), a.contexts = { trace: $r(r), ...a.contexts };
      const c = Es(this, r);
      return a.sdkProcessingMetadata = { dynamicSamplingContext: c, ...a.sdkProcessingMetadata }, a;
    });
  }
  _captureEvent(t, n = {}, r = D(), s = re()) {
    return h && Ue(t) && p.log(`Captured error event \`${Un(t)[0] || "<unknown>"}\``), this._processEvent(t, n, r, s).then((o) => o.event_id, (o) => {
      h && (Kt(o) ? p.log(o.message) : Xt(o) ? p.warn(o.message) : p.warn(o));
    });
  }
  _processEvent(t, n, r, s) {
    const o = this.getOptions(), { sampleRate: i } = o, a = Hn(t), c = Ue(t), u = t.type || "error", f = `before send for type \`${u}\``, l = typeof i > "u" ? void 0 : as(i);
    if (c && typeof l == "number" && Math.random() > l)
      return this.recordDroppedEvent("sample_rate", "error"), ot(Pe(`Discarding event because it's not included in the random sample (sampling rate = ${i})`));
    const m = u === "replay_event" ? "replay" : u;
    return this._prepareEvent(t, n, r, s).then((d) => {
      if (d === null)
        throw this.recordDroppedEvent("event_processor", m), Pe("An event processor returned `null`, will not send event.");
      if (n.data && n.data.__sentry__ === true)
        return d;
      const K = bo(this, o, d, n);
      return So(K, f);
    }).then((d) => {
      var _a3;
      if (d === null) {
        if (this.recordDroppedEvent("before_send", m), a) {
          const ve = 1 + (t.spans || []).length;
          this.recordDroppedEvent("before_send", "span", ve);
        }
        throw Pe(`${f} returned \`null\`, will not send event.`);
      }
      const _ = r.getSession() || s.getSession();
      if (c && _ && this._updateSessionFromEvent(_, d), a) {
        const E = ((_a3 = d.sdkProcessingMetadata) == null ? void 0 : _a3.spanCountBeforeProcessing) || 0, ve = d.spans ? d.spans.length : 0, pt = E - ve;
        pt > 0 && this.recordDroppedEvent("before_send", "span", pt);
      }
      const K = d.transaction_info;
      if (a && K && d.transaction !== t.transaction) {
        const E = "custom";
        d.transaction_info = { ...K, source: E };
      }
      return this.sendEvent(d, n), d;
    }).then(null, (d) => {
      throw Kt(d) || Xt(d) ? d : (this.captureException(d, { mechanism: { handled: false, type: "internal" }, data: { __sentry__: true }, originalException: d }), le(`Event processing pipeline threw an error, original event will not be sent. Details have been sent as a new event.
Reason: ${d}`));
    });
  }
  _process(t) {
    this._numProcessing++, t.then((n) => (this._numProcessing--, n), (n) => (this._numProcessing--, n));
  }
  _clearOutcomes() {
    const t = this._outcomes;
    return this._outcomes = {}, Object.entries(t).map(([n, r]) => {
      const [s, o] = n.split(":");
      return { reason: s, category: o, quantity: r };
    });
  }
  _flushOutcomes() {
    h && p.log("Flushing outcomes...");
    const t = this._clearOutcomes();
    if (t.length === 0) {
      h && p.log("No outcomes to send");
      return;
    }
    if (!this._dsn) {
      h && p.log("No dsn provided, will not send outcomes");
      return;
    }
    h && p.log("Sending outcomes:", t);
    const n = mo(t, this._options.tunnel && se(this._dsn));
    this.sendEnvelope(n);
  }
}
function So(e, t) {
  const n = `${t} must return \`null\` or a valid event.`;
  if (ee(e))
    return e.then((r) => {
      if (!J(r) && r !== null)
        throw le(n);
      return r;
    }, (r) => {
      throw le(`${t} rejected with ${r}`);
    });
  if (!J(e) && e !== null)
    throw le(n);
  return e;
}
function bo(e, t, n, r) {
  const { beforeSend: s, beforeSendTransaction: o, beforeSendSpan: i, ignoreSpans: a } = t;
  let c = n;
  if (Ue(c) && s)
    return s(c, r);
  if (Hn(c)) {
    if (i || a) {
      const u = go(c);
      if ((a == null ? void 0 : a.length) && At(u, a))
        return null;
      if (i) {
        const f = i(u);
        f ? c = ne(n, _o(f)) : Dt();
      }
      if (c.spans) {
        const f = [], l = c.spans;
        for (const d of l) {
          if ((a == null ? void 0 : a.length) && At(d, a)) {
            gs(l, d);
            continue;
          }
          if (i) {
            const _ = i(d);
            _ ? f.push(_) : (Dt(), f.push(d));
          } else
            f.push(d);
        }
        const m = c.spans.length - f.length;
        m && e.recordDroppedEvent("before_send", "span", m), c.spans = f;
      }
    }
    if (o) {
      if (c.spans) {
        const u = c.spans.length;
        c.sdkProcessingMetadata = { ...n.sdkProcessingMetadata, spanCountBeforeProcessing: u };
      }
      return o(c, r);
    }
  }
  return c;
}
function Ue(e) {
  return e.type === void 0;
}
function Hn(e) {
  return e.type === "transaction";
}
function Io(e) {
  let t = 0;
  return e.name && (t += e.name.length * 2), typeof e.value == "string" ? t += e.value.length * 2 : t += 8, t + Wn(e.attributes);
}
function To(e) {
  let t = 0;
  return e.message && (t += e.message.length * 2), t + Wn(e.attributes);
}
function Wn(e) {
  if (!e)
    return 0;
  let t = 0;
  return Object.values(e).forEach((n) => {
    Array.isArray(n) ? t += n.length * Jt(n[0]) : ye(n) ? t += Jt(n) : t += 100;
  }), t;
}
function Jt(e) {
  return typeof e == "string" ? e.length * 2 : typeof e == "number" ? 8 : typeof e == "boolean" ? 4 : 0;
}
function wo(e, t) {
  t.debug === true && (h ? p.enable() : z(() => {
    console.warn("[Sentry] Cannot initialize SDK with `debug` option using a non-debug bundle.");
  })), D().update(t.initialScope);
  const r = new e(t);
  return vo(r), r.init(), r;
}
function vo(e) {
  D().setClient(e);
}
const Gn = Symbol.for("SentryBufferFullError");
function qn(e = 100) {
  const t = /* @__PURE__ */ new Set();
  function n() {
    return t.size < e;
  }
  function r(i) {
    t.delete(i);
  }
  function s(i) {
    if (!n())
      return ot(Gn);
    const a = i();
    return t.add(a), a.then(() => r(a), () => r(a)), a;
  }
  function o(i) {
    if (!t.size)
      return be(true);
    const a = Promise.allSettled(Array.from(t)).then(() => true);
    if (!i)
      return a;
    const c = [a, new Promise((u) => setTimeout(() => u(false), i))];
    return Promise.race(c);
  }
  return { get $() {
    return Array.from(t);
  }, add: s, drain: o };
}
const ko = 60 * 1e3;
function Oo(e, t = Date.now()) {
  const n = parseInt(`${e}`, 10);
  if (!isNaN(n))
    return n * 1e3;
  const r = Date.parse(`${e}`);
  return isNaN(r) ? ko : r - t;
}
function Ro(e, t) {
  return e[t] || e.all || 0;
}
function xo(e, t, n = Date.now()) {
  return Ro(e, t) > n;
}
function No(e, { statusCode: t, headers: n }, r = Date.now()) {
  const s = { ...e }, o = n == null ? void 0 : n["x-sentry-rate-limits"], i = n == null ? void 0 : n["retry-after"];
  if (o)
    for (const a of o.trim().split(",")) {
      const [c, u, , , f] = a.split(":", 5), l = parseInt(c, 10), m = (isNaN(l) ? 60 : l) * 1e3;
      if (!u)
        s.all = r + m;
      else
        for (const d of u.split(";"))
          d === "metric_bucket" ? (!f || f.split(";").includes("custom")) && (s[d] = r + m) : s[d] = r + m;
    }
  else
    i ? s.all = r + Oo(i, r) : t === 429 && (s.all = r + 60 * 1e3);
  return s;
}
const Po = 64;
function Do(e, t, n = qn(e.bufferSize || Po)) {
  let r = {};
  const s = (i) => n.drain(i);
  function o(i) {
    const a = [];
    if (Lt(i, (l, m) => {
      const d = Mt(m);
      xo(r, d) ? e.recordDroppedEvent("ratelimit_backoff", d) : a.push(l);
    }), a.length === 0)
      return Promise.resolve({});
    const c = X(i[0], a), u = (l) => {
      Lt(c, (m, d) => {
        e.recordDroppedEvent(l, Mt(d));
      });
    }, f = () => t({ body: Os(c) }).then((l) => (l.statusCode !== void 0 && (l.statusCode < 200 || l.statusCode >= 300) && h && p.warn(`Sentry responded with status code ${l.statusCode} to sent event.`), r = No(r, l), l), (l) => {
      throw u("network_error"), h && p.error("Encountered error running transport request:", l), l;
    });
    return n.add(f).then((l) => l, (l) => {
      if (l === Gn)
        return h && p.error("Skipped sending event because buffer is full."), u("queue_overflow"), Promise.resolve({});
      throw l;
    });
  }
  return { send: o, flush: s };
}
function De(e) {
  if (!e)
    return {};
  const t = e.match(/^(([^:/?#]+):)?(\/\/([^/?#]*))?([^?#]*)(\?([^#]*))?(#(.*))?$/);
  if (!t)
    return {};
  const n = t[6] || "", r = t[8] || "";
  return { host: t[4], path: t[5], protocol: t[2], search: n, hash: r, relative: t[5] + n + r };
}
function Co(e) {
  var _a3;
  "aggregates" in e ? ((_a3 = e.attrs) == null ? void 0 : _a3.ip_address) === void 0 && (e.attrs = { ...e.attrs, ip_address: "{{auto}}" }) : e.ipAddress === void 0 && (e.ipAddress = "{{auto}}");
}
function Ao(e, t, n = [t], r = "npm") {
  const s = e._metadata || {};
  s.sdk || (s.sdk = { name: `sentry.javascript.${t}`, packages: n.map((o) => ({ name: `${r}:@sentry/${o}`, version: L })), version: L }), e._metadata = s;
}
const Lo = 100;
function $(e, t) {
  const n = b(), r = re();
  if (!n)
    return;
  const { beforeBreadcrumb: s = null, maxBreadcrumbs: o = Lo } = n.getOptions();
  if (o <= 0)
    return;
  const a = { timestamp: te(), ...e }, c = s ? z(() => s(a, t)) : a;
  c !== null && (n.emit && n.emit("beforeAddBreadcrumb", c, t), r.addBreadcrumb(c, o));
}
let Zt;
const Mo = "FunctionToString", Qt = /* @__PURE__ */ new WeakMap(), Fo = () => ({ name: Mo, setupOnce() {
  Zt = Function.prototype.toString;
  try {
    Function.prototype.toString = function(...e) {
      const t = tt(this), n = Qt.has(b()) && t !== void 0 ? t : this;
      return Zt.apply(n, e);
    };
  } catch {
  }
}, setup(e) {
  Qt.set(e, true);
} }), $o = Fo, Uo = [/^Script error\.?$/, /^Javascript error: Script error\.? on line 0$/, /^ResizeObserver loop completed with undelivered notifications.$/, /^Cannot redefine property: googletag$/, /^Can't find variable: gmo$/, /^undefined is not an object \(evaluating 'a\.[A-Z]'\)$/, `can't redefine non-configurable property "solana"`, "vv().getRestrictions is not a function. (In 'vv().getRestrictions(1,a)', 'vv().getRestrictions' is undefined)", "Can't find variable: _AutofillCallbackHandler", /^Non-Error promise rejection captured with value: Object Not Found Matching Id:\d+, MethodName:simulateEvent, ParamCount:\d+$/, /^Java exception was raised during method invocation$/], Bo = "EventFilters", jo = (e = {}) => {
  let t;
  return { name: Bo, setup(n) {
    const r = n.getOptions();
    t = en(e, r);
  }, processEvent(n, r, s) {
    if (!t) {
      const o = s.getOptions();
      t = en(e, o);
    }
    return Wo(n, t) ? null : n;
  } };
}, Ho = (e = {}) => ({ ...jo(e), name: "InboundFilters" });
function en(e = {}, t = {}) {
  return { allowUrls: [...e.allowUrls || [], ...t.allowUrls || []], denyUrls: [...e.denyUrls || [], ...t.denyUrls || []], ignoreErrors: [...e.ignoreErrors || [], ...t.ignoreErrors || [], ...e.disableErrorDefaults ? [] : Uo], ignoreTransactions: [...e.ignoreTransactions || [], ...t.ignoreTransactions || []] };
}
function Wo(e, t) {
  if (e.type) {
    if (e.type === "transaction" && qo(e, t.ignoreTransactions))
      return h && p.warn(`Event dropped due to being matched by \`ignoreTransactions\` option.
Event: ${A(e)}`), true;
  } else {
    if (Go(e, t.ignoreErrors))
      return h && p.warn(`Event dropped due to being matched by \`ignoreErrors\` option.
Event: ${A(e)}`), true;
    if (Ko(e))
      return h && p.warn(`Event dropped due to not having an error message, error type or stacktrace.
Event: ${A(e)}`), true;
    if (zo(e, t.denyUrls))
      return h && p.warn(`Event dropped due to being matched by \`denyUrls\` option.
Event: ${A(e)}.
Url: ${me(e)}`), true;
    if (!Yo(e, t.allowUrls))
      return h && p.warn(`Event dropped due to not being matched by \`allowUrls\` option.
Event: ${A(e)}.
Url: ${me(e)}`), true;
  }
  return false;
}
function Go(e, t) {
  return (t == null ? void 0 : t.length) ? Un(e).some((n) => Se(n, t)) : false;
}
function qo(e, t) {
  if (!(t == null ? void 0 : t.length))
    return false;
  const n = e.transaction;
  return n ? Se(n, t) : false;
}
function zo(e, t) {
  if (!(t == null ? void 0 : t.length))
    return false;
  const n = me(e);
  return n ? Se(n, t) : false;
}
function Yo(e, t) {
  if (!(t == null ? void 0 : t.length))
    return true;
  const n = me(e);
  return n ? Se(n, t) : true;
}
function Xo(e = []) {
  for (let t = e.length - 1; t >= 0; t--) {
    const n = e[t];
    if (n && n.filename !== "<anonymous>" && n.filename !== "[native code]")
      return n.filename || null;
  }
  return null;
}
function me(e) {
  var _a3, _b2, _c2;
  try {
    const n = (_c2 = (_b2 = [...((_a3 = e.exception) == null ? void 0 : _a3.values) ?? []].reverse().find((r) => {
      var _a4, _b3, _c3;
      return ((_a4 = r.mechanism) == null ? void 0 : _a4.parent_id) === void 0 && ((_c3 = (_b3 = r.stacktrace) == null ? void 0 : _b3.frames) == null ? void 0 : _c3.length);
    })) == null ? void 0 : _b2.stacktrace) == null ? void 0 : _c2.frames;
    return n ? Xo(n) : null;
  } catch {
    return h && p.error(`Cannot extract url for event ${A(e)}`), null;
  }
}
function Ko(e) {
  var _a3, _b2;
  return ((_b2 = (_a3 = e.exception) == null ? void 0 : _a3.values) == null ? void 0 : _b2.length) ? !e.message && !e.exception.values.some((t) => t.stacktrace || t.type && t.type !== "Error" || t.value) : false;
}
function Vo(e, t, n, r, s, o) {
  var _a3;
  if (!((_a3 = s.exception) == null ? void 0 : _a3.values) || !o || !P(o.originalException, Error))
    return;
  const i = s.exception.values.length > 0 ? s.exception.values[s.exception.values.length - 1] : void 0;
  i && (s.exception.values = Be(e, t, r, o.originalException, n, s.exception.values, i, 0));
}
function Be(e, t, n, r, s, o, i, a) {
  if (o.length >= n + 1)
    return o;
  let c = [...o];
  if (P(r[s], Error)) {
    tn(i, a);
    const u = e(t, r[s]), f = c.length;
    nn(u, s, f, a), c = Be(e, t, n, r[s], s, [u, ...c], u, f);
  }
  return Array.isArray(r.errors) && r.errors.forEach((u, f) => {
    if (P(u, Error)) {
      tn(i, a);
      const l = e(t, u), m = c.length;
      nn(l, `errors[${f}]`, m, a), c = Be(e, t, n, u, s, [l, ...c], l, m);
    }
  }), c;
}
function tn(e, t) {
  e.mechanism = { handled: true, type: "auto.core.linked_errors", ...e.mechanism, ...e.type === "AggregateError" && { is_exception_group: true }, exception_id: t };
}
function nn(e, t, n, r) {
  e.mechanism = { handled: true, ...e.mechanism, type: "chained", source: t, exception_id: n, parent_id: r };
}
function Jo(e) {
  const t = "console";
  U(t, e), B(t, Zo);
}
function Zo() {
  "console" in g && er.forEach(function(e) {
    e in g.console && I(g.console, e, function(t) {
      return pe[e] = t, function(...n) {
        var _a3;
        w("console", { args: n, level: e }), (_a3 = pe[e]) == null ? void 0 : _a3.apply(g.console, n);
      };
    });
  });
}
function Qo(e) {
  return e === "warn" ? "warning" : ["fatal", "error", "warning", "log", "info", "debug"].includes(e) ? e : "log";
}
const ei = "Dedupe", ti = () => {
  let e;
  return { name: ei, processEvent(t) {
    if (t.type)
      return t;
    try {
      if (ri(t, e))
        return h && p.warn("Event dropped due to being a duplicate of previously captured event."), null;
    } catch {
    }
    return e = t;
  } };
}, ni = ti;
function ri(e, t) {
  return t ? !!(si(e, t) || oi(e, t)) : false;
}
function si(e, t) {
  const n = e.message, r = t.message;
  return !(!n && !r || n && !r || !n && r || n !== r || !Yn(e, t) || !zn(e, t));
}
function oi(e, t) {
  const n = rn(t), r = rn(e);
  return !(!n || !r || n.type !== r.type || n.value !== r.value || !Yn(e, t) || !zn(e, t));
}
function zn(e, t) {
  let n = gt(e), r = gt(t);
  if (!n && !r)
    return true;
  if (n && !r || !n && r || (n = n, r = r, r.length !== n.length))
    return false;
  for (let s = 0; s < r.length; s++) {
    const o = r[s], i = n[s];
    if (o.filename !== i.filename || o.lineno !== i.lineno || o.colno !== i.colno || o.function !== i.function)
      return false;
  }
  return true;
}
function Yn(e, t) {
  let n = e.fingerprint, r = t.fingerprint;
  if (!n && !r)
    return true;
  if (n && !r || !n && r)
    return false;
  n = n, r = r;
  try {
    return n.join("") === r.join("");
  } catch {
    return false;
  }
}
function rn(e) {
  var _a3, _b2;
  return (_b2 = (_a3 = e.exception) == null ? void 0 : _a3.values) == null ? void 0 : _b2[0];
}
function Xn(e) {
  if (e !== void 0)
    return e >= 400 && e < 500 ? "warning" : e >= 500 ? "error" : void 0;
}
const Q = g;
function ii() {
  return "history" in Q && !!Q.history;
}
function ai() {
  if (!("fetch" in Q))
    return false;
  try {
    return new Headers(), new Request("http://www.example.com"), new Response(), true;
  } catch {
    return false;
  }
}
function je(e) {
  return e && /^function\s+\w+\(\)\s+\{\s+\[native code\]\s+\}$/.test(e.toString());
}
function ci() {
  var _a3;
  if (typeof EdgeRuntime == "string")
    return true;
  if (!ai())
    return false;
  if (je(Q.fetch))
    return true;
  let e = false;
  const t = Q.document;
  if (t && typeof t.createElement == "function")
    try {
      const n = t.createElement("iframe");
      n.hidden = true, t.head.appendChild(n), ((_a3 = n.contentWindow) == null ? void 0 : _a3.fetch) && (e = je(n.contentWindow.fetch)), t.head.removeChild(n);
    } catch (n) {
      h && p.warn("Could not create sandbox iframe for pure fetch check, bailing to window.fetch: ", n);
    }
  return e;
}
function ui(e, t) {
  const n = "fetch";
  U(n, e), B(n, () => fi(void 0, t));
}
function fi(e, t = false) {
  t && !ci() || I(g, "fetch", function(n) {
    return function(...r) {
      const s = new Error(), { method: o, url: i } = li(r), a = { args: r, fetchData: { method: o, url: i }, startTimestamp: R() * 1e3, virtualError: s, headers: di(r) };
      return e || w("fetch", { ...a }), n.apply(g, r).then(async (c) => (e ? e(c) : w("fetch", { ...a, endTimestamp: R() * 1e3, response: c }), c), (c) => {
        if (w("fetch", { ...a, endTimestamp: R() * 1e3, error: c }), Je(c) && c.stack === void 0 && (c.stack = s.stack, F(c, "framesToPop", 1)), c instanceof TypeError && (c.message === "Failed to fetch" || c.message === "Load failed" || c.message === "NetworkError when attempting to fetch resource."))
          try {
            const u = new URL(a.fetchData.url);
            c.message = `${c.message} (${u.host})`;
          } catch {
          }
        throw c;
      });
    };
  });
}
function He(e, t) {
  return !!e && typeof e == "object" && !!e[t];
}
function sn(e) {
  return typeof e == "string" ? e : e ? He(e, "url") ? e.url : e.toString ? e.toString() : "" : "";
}
function li(e) {
  if (e.length === 0)
    return { method: "GET", url: "" };
  if (e.length === 2) {
    const [n, r] = e;
    return { url: sn(n), method: He(r, "method") ? String(r.method).toUpperCase() : "GET" };
  }
  const t = e[0];
  return { url: sn(t), method: He(t, "method") ? String(t.method).toUpperCase() : "GET" };
}
function di(e) {
  const [t, n] = e;
  try {
    if (typeof n == "object" && n !== null && "headers" in n && n.headers)
      return new Headers(n.headers);
    if (_r(t))
      return new Headers(t.headers);
  } catch {
  }
}
function pi() {
  return "npm";
}
const y = g;
let We = 0;
function Kn() {
  return We > 0;
}
function hi() {
  We++, setTimeout(() => {
    We--;
  });
}
function G(e, t = {}) {
  function n(s) {
    return typeof s == "function";
  }
  if (!n(e))
    return e;
  try {
    const s = e.__sentry_wrapped__;
    if (s)
      return typeof s == "function" ? s : e;
    if (tt(e))
      return e;
  } catch {
    return e;
  }
  const r = function(...s) {
    try {
      const o = s.map((i) => G(i, t));
      return e.apply(this, o);
    } catch (o) {
      throw hi(), Fr((i) => {
        i.addEventProcessor((a) => (t.mechanism && (Ae(a, void 0, void 0), j(a, t.mechanism)), a.extra = { ...a.extra, arguments: s }, a)), it(o);
      }), o;
    }
  };
  try {
    for (const s in e)
      Object.prototype.hasOwnProperty.call(e, s) && (r[s] = e[s]);
  } catch {
  }
  _n(r, e), F(e, "__sentry_wrapped__", r);
  try {
    Object.getOwnPropertyDescriptor(r, "name").configurable && Object.defineProperty(r, "name", { get() {
      return e.name;
    } });
  } catch {
  }
  return r;
}
function mi() {
  const e = et(), { referrer: t } = y.document || {}, { userAgent: n } = y.navigator || {}, r = { ...t && { Referer: t }, ...n && { "User-Agent": n } };
  return { url: e, headers: r };
}
function at(e, t) {
  const n = ct(e, t), r = { type: Si(t), value: bi(t) };
  return n.length && (r.stacktrace = { frames: n }), r.type === void 0 && r.value === "" && (r.value = "Unrecoverable error caught"), r;
}
function gi(e, t, n, r) {
  var _a3;
  const o = (_a3 = b()) == null ? void 0 : _a3.getOptions().normalizeDepth, i = ki(t), a = { __serialized__: xn(t, o) };
  if (i)
    return { exception: { values: [at(e, i)] }, extra: a };
  const c = { exception: { values: [{ type: Ee(t) ? t.constructor.name : r ? "UnhandledRejection" : "Error", value: wi(t, { isUnhandledRejection: r }) }] }, extra: a };
  if (n) {
    const u = ct(e, n);
    u.length && (c.exception.values[0].stacktrace = { frames: u });
  }
  return c;
}
function Ce(e, t) {
  return { exception: { values: [at(e, t)] } };
}
function ct(e, t) {
  const n = t.stacktrace || t.stack || "", r = yi(t), s = Ei(t);
  try {
    return e(n, r, s);
  } catch {
  }
  return [];
}
const _i = /Minified React error #\d+;/i;
function yi(e) {
  return e && _i.test(e.message) ? 1 : 0;
}
function Ei(e) {
  return typeof e.framesToPop == "number" ? e.framesToPop : 0;
}
function Vn(e) {
  return typeof WebAssembly < "u" && typeof WebAssembly.Exception < "u" ? e instanceof WebAssembly.Exception : false;
}
function Si(e) {
  const t = e == null ? void 0 : e.name;
  return !t && Vn(e) ? e.message && Array.isArray(e.message) && e.message.length == 2 ? e.message[0] : "WebAssembly.Exception" : t;
}
function bi(e) {
  const t = e == null ? void 0 : e.message;
  return Vn(e) ? Array.isArray(e.message) && e.message.length == 2 ? e.message[1] : "wasm exception" : t ? t.error && typeof t.error.message == "string" ? t.error.message : t : "No error message";
}
function Ii(e, t, n, r) {
  const s = (n == null ? void 0 : n.syntheticException) || void 0, o = ut(e, t, s, r);
  return j(o), o.level = "error", (n == null ? void 0 : n.event_id) && (o.event_id = n.event_id), be(o);
}
function Ti(e, t, n = "info", r, s) {
  const o = (r == null ? void 0 : r.syntheticException) || void 0, i = Ge(e, t, o, s);
  return i.level = n, (r == null ? void 0 : r.event_id) && (i.event_id = r.event_id), be(i);
}
function ut(e, t, n, r, s) {
  let o;
  if (hn(t) && t.error)
    return Ce(e, t.error);
  if (yt(t) || pr(t)) {
    const i = t;
    if ("stack" in t)
      o = Ce(e, t);
    else {
      const a = i.name || (yt(i) ? "DOMError" : "DOMException"), c = i.message ? `${a}: ${i.message}` : a;
      o = Ge(e, c, n, r), Ae(o, c);
    }
    return "code" in i && (o.tags = { ...o.tags, "DOMException.code": `${i.code}` }), o;
  }
  return Je(t) ? Ce(e, t) : J(t) || Ee(t) ? (o = gi(e, t, n, s), j(o, { synthetic: true }), o) : (o = Ge(e, t, n, r), Ae(o, `${t}`, void 0), j(o, { synthetic: true }), o);
}
function Ge(e, t, n, r) {
  const s = {};
  if (r && n) {
    const o = ct(e, n);
    o.length && (s.exception = { values: [{ value: t, stacktrace: { frames: o } }] }), j(s, { synthetic: true });
  }
  if (Ze(t)) {
    const { __sentry_template_string__: o, __sentry_template_values__: i } = t;
    return s.logentry = { message: o, params: i }, s;
  }
  return s.message = t, s;
}
function wi(e, { isUnhandledRejection: t }) {
  const n = br(e), r = t ? "promise rejection" : "exception";
  return hn(e) ? `Event \`ErrorEvent\` captured as ${r} with message \`${e.message}\`` : Ee(e) ? `Event \`${vi(e)}\` (type=${e.type}) captured as ${r}` : `Object captured as ${r} with keys: ${n}`;
}
function vi(e) {
  try {
    const t = Object.getPrototypeOf(e);
    return t ? t.constructor.name : void 0;
  } catch {
  }
}
function ki(e) {
  for (const t in e)
    if (Object.prototype.hasOwnProperty.call(e, t)) {
      const n = e[t];
      if (n instanceof Error)
        return n;
    }
}
class Oi extends Eo {
  constructor(t) {
    var _a3;
    const n = Ri(t), r = y.SENTRY_SDK_SOURCE || pi();
    Ao(n, "browser", ["browser"], r), ((_a3 = n._metadata) == null ? void 0 : _a3.sdk) && (n._metadata.sdk.settings = { infer_ip: n.sendDefaultPii ? "auto" : "never", ...n._metadata.sdk.settings }), super(n);
    const { sendDefaultPii: s, sendClientReports: o, enableLogs: i, _experiments: a } = this._options;
    y.document && (o || i || (a == null ? void 0 : a.enableMetrics)) && y.document.addEventListener("visibilitychange", () => {
      y.document.visibilityState === "hidden" && (o && this._flushOutcomes(), i && Ln(this), (a == null ? void 0 : a.enableMetrics) && Fn(this));
    }), s && this.on("beforeSendSession", Co);
  }
  eventFromException(t, n) {
    return Ii(this._options.stackParser, t, n, this._options.attachStacktrace);
  }
  eventFromMessage(t, n = "info", r) {
    return Ti(this._options.stackParser, t, n, r, this._options.attachStacktrace);
  }
  _prepareEvent(t, n, r, s) {
    return t.platform = t.platform || "javascript", super._prepareEvent(t, n, r, s);
  }
}
function Ri(e) {
  var _a3;
  return { release: typeof __SENTRY_RELEASE__ == "string" ? __SENTRY_RELEASE__ : (_a3 = y.SENTRY_RELEASE) == null ? void 0 : _a3.id, sendClientReports: true, parentSpanIsAlwaysRootSpan: true, ...e };
}
const xi = typeof __SENTRY_DEBUG__ > "u" || __SENTRY_DEBUG__, S = g, Ni = 1e3;
let on, qe, ze;
function Pi(e) {
  const t = "dom";
  U(t, e), B(t, Di);
}
function Di() {
  if (!S.document)
    return;
  const e = w.bind(null, "dom"), t = an(e, true);
  S.document.addEventListener("click", t, false), S.document.addEventListener("keypress", t, false), ["EventTarget", "Node"].forEach((n) => {
    var _a3, _b2;
    const s = (_a3 = S[n]) == null ? void 0 : _a3.prototype;
    ((_b2 = s == null ? void 0 : s.hasOwnProperty) == null ? void 0 : _b2.call(s, "addEventListener")) && (I(s, "addEventListener", function(o) {
      return function(i, a, c) {
        if (i === "click" || i == "keypress")
          try {
            const u = this.__sentry_instrumentation_handlers__ = this.__sentry_instrumentation_handlers__ || {}, f = u[i] = u[i] || { refCount: 0 };
            if (!f.handler) {
              const l = an(e);
              f.handler = l, o.call(this, i, l, c);
            }
            f.refCount++;
          } catch {
          }
        return o.call(this, i, a, c);
      };
    }), I(s, "removeEventListener", function(o) {
      return function(i, a, c) {
        if (i === "click" || i == "keypress")
          try {
            const u = this.__sentry_instrumentation_handlers__ || {}, f = u[i];
            f && (f.refCount--, f.refCount <= 0 && (o.call(this, i, f.handler, c), f.handler = void 0, delete u[i]), Object.keys(u).length === 0 && delete this.__sentry_instrumentation_handlers__);
          } catch {
          }
        return o.call(this, i, a, c);
      };
    }));
  });
}
function Ci(e) {
  if (e.type !== qe)
    return false;
  try {
    if (!e.target || e.target._sentryId !== ze)
      return false;
  } catch {
  }
  return true;
}
function Ai(e, t) {
  return e !== "keypress" ? false : (t == null ? void 0 : t.tagName) ? !(t.tagName === "INPUT" || t.tagName === "TEXTAREA" || t.isContentEditable) : true;
}
function an(e, t = false) {
  return (n) => {
    if (!n || n._sentryCaptured)
      return;
    const r = Li(n);
    if (Ai(n.type, r))
      return;
    F(n, "_sentryCaptured", true), r && !r._sentryId && F(r, "_sentryId", T());
    const s = n.type === "keypress" ? "input" : n.type;
    Ci(n) || (e({ event: n, name: s, global: t }), qe = n.type, ze = r ? r._sentryId : void 0), clearTimeout(on), on = S.setTimeout(() => {
      ze = void 0, qe = void 0;
    }, Ni);
  };
}
function Li(e) {
  try {
    return e.target;
  } catch {
    return null;
  }
}
let ae;
function Jn(e) {
  const t = "history";
  U(t, e), B(t, Mi);
}
function Mi() {
  if (S.addEventListener("popstate", () => {
    const t = S.location.href, n = ae;
    if (ae = t, n === t)
      return;
    w("history", { from: n, to: t });
  }), !ii())
    return;
  function e(t) {
    return function(...n) {
      const r = n.length > 2 ? n[2] : void 0;
      if (r) {
        const s = ae, o = Fi(String(r));
        if (ae = o, s === o)
          return t.apply(this, n);
        w("history", { from: s, to: o });
      }
      return t.apply(this, n);
    };
  }
  I(S.history, "pushState", e), I(S.history, "replaceState", e);
}
function Fi(e) {
  try {
    return new URL(e, S.location.origin).toString();
  } catch {
    return e;
  }
}
const de = {};
function $i(e) {
  const t = de[e];
  if (t)
    return t;
  let n = S[e];
  if (je(n))
    return de[e] = n.bind(S);
  const r = S.document;
  if (r && typeof r.createElement == "function")
    try {
      const s = r.createElement("iframe");
      s.hidden = true, r.head.appendChild(s);
      const o = s.contentWindow;
      (o == null ? void 0 : o[e]) && (n = o[e]), r.head.removeChild(s);
    } catch (s) {
      xi && p.warn(`Could not create sandbox iframe for ${e} check, bailing to window.${e}: `, s);
    }
  return n && (de[e] = n.bind(S));
}
function Ui(e) {
  de[e] = void 0;
}
const V = "__sentry_xhr_v3__";
function Bi(e) {
  const t = "xhr";
  U(t, e), B(t, ji);
}
function ji() {
  if (!S.XMLHttpRequest)
    return;
  const e = XMLHttpRequest.prototype;
  e.open = new Proxy(e.open, { apply(t, n, r) {
    const s = new Error(), o = R() * 1e3, i = O(r[0]) ? r[0].toUpperCase() : void 0, a = Hi(r[1]);
    if (!i || !a)
      return t.apply(n, r);
    n[V] = { method: i, url: a, request_headers: {} }, i === "POST" && a.match(/sentry_key/) && (n.__sentry_own_request__ = true);
    const c = () => {
      const u = n[V];
      if (u && n.readyState === 4) {
        try {
          u.status_code = n.status;
        } catch {
        }
        const f = { endTimestamp: R() * 1e3, startTimestamp: o, xhr: n, virtualError: s };
        w("xhr", f);
      }
    };
    return "onreadystatechange" in n && typeof n.onreadystatechange == "function" ? n.onreadystatechange = new Proxy(n.onreadystatechange, { apply(u, f, l) {
      return c(), u.apply(f, l);
    } }) : n.addEventListener("readystatechange", c), n.setRequestHeader = new Proxy(n.setRequestHeader, { apply(u, f, l) {
      const [m, d] = l, _ = f[V];
      return _ && O(m) && O(d) && (_.request_headers[m.toLowerCase()] = d), u.apply(f, l);
    } }), t.apply(n, r);
  } }), e.send = new Proxy(e.send, { apply(t, n, r) {
    const s = n[V];
    if (!s)
      return t.apply(n, r);
    r[0] !== void 0 && (s.body = r[0]);
    const o = { startTimestamp: R() * 1e3, xhr: n };
    return w("xhr", o), t.apply(n, r);
  } });
}
function Hi(e) {
  if (O(e))
    return e;
  try {
    return e.toString();
  } catch {
  }
}
const Wi = 40;
function Gi(e, t = $i("fetch")) {
  let n = 0, r = 0;
  async function s(o) {
    const i = o.body.length;
    n += i, r++;
    const a = { body: o.body, method: "POST", referrerPolicy: "strict-origin", headers: e.headers, keepalive: n <= 6e4 && r < 15, ...e.fetchOptions };
    try {
      const c = await t(e.url, a);
      return { statusCode: c.status, headers: { "x-sentry-rate-limits": c.headers.get("X-Sentry-Rate-Limits"), "retry-after": c.headers.get("Retry-After") } };
    } catch (c) {
      throw Ui("fetch"), c;
    } finally {
      n -= i, r--;
    }
  }
  return Do(e, s, qn(e.bufferSize || Wi));
}
const qi = 30, zi = 50;
function Ye(e, t, n, r) {
  const s = { filename: e, function: t === "<anonymous>" ? M : t, in_app: true };
  return n !== void 0 && (s.lineno = n), r !== void 0 && (s.colno = r), s;
}
const Yi = /^\s*at (\S+?)(?::(\d+))(?::(\d+))\s*$/i, Xi = /^\s*at (?:(.+?\)(?: \[.+\])?|.*?) ?\((?:address at )?)?(?:async )?((?:<anonymous>|[-a-z]+:|.*bundle|\/)?.*?)(?::(\d+))?(?::(\d+))?\)?\s*$/i, Ki = /\((\S*)(?::(\d+))(?::(\d+))\)/, Vi = /at (.+?) ?\(data:(.+?),/, Ji = (e) => {
  const t = e.match(Vi);
  if (t)
    return { filename: `<data:${t[2]}>`, function: t[1] };
  const n = Yi.exec(e);
  if (n) {
    const [, s, o, i] = n;
    return Ye(s, M, +o, +i);
  }
  const r = Xi.exec(e);
  if (r) {
    if (r[2] && r[2].indexOf("eval") === 0) {
      const a = Ki.exec(r[2]);
      a && (r[2] = a[1], r[3] = a[2], r[4] = a[3]);
    }
    const [o, i] = Zn(r[1] || M, r[2]);
    return Ye(i, o, r[3] ? +r[3] : void 0, r[4] ? +r[4] : void 0);
  }
}, Zi = [qi, Ji], Qi = /^\s*(.*?)(?:\((.*?)\))?(?:^|@)?((?:[-a-z]+)?:\/.*?|\[native code\]|[^@]*(?:bundle|\d+\.js)|\/[\w\-. /=]+)(?::(\d+))?(?::(\d+))?\s*$/i, ea = /(\S+) line (\d+)(?: > eval line \d+)* > eval/i, ta = (e) => {
  const t = Qi.exec(e);
  if (t) {
    if (t[3] && t[3].indexOf(" > eval") > -1) {
      const o = ea.exec(t[3]);
      o && (t[1] = t[1] || "eval", t[3] = o[1], t[4] = o[2], t[5] = "");
    }
    let r = t[3], s = t[1] || M;
    return [s, r] = Zn(s, r), Ye(r, s, t[4] ? +t[4] : void 0, t[5] ? +t[5] : void 0);
  }
}, na = [zi, ta], ra = [Zi, na], sa = dn(...ra), Zn = (e, t) => {
  const n = e.indexOf("safari-extension") !== -1, r = e.indexOf("safari-web-extension") !== -1;
  return n || r ? [e.indexOf("@") !== -1 ? e.split("@")[0] : M, n ? `safari-extension:${t}` : `safari-web-extension:${t}`] : [e, t];
}, Ie = typeof __SENTRY_DEBUG__ > "u" || __SENTRY_DEBUG__, ce = 1024, oa = "Breadcrumbs", ia = (e = {}) => {
  const t = { console: true, dom: true, fetch: true, history: true, sentry: true, xhr: true, ...e };
  return { name: oa, setup(n) {
    t.console && Jo(fa(n)), t.dom && Pi(ua(n, t.dom)), t.xhr && Bi(la(n)), t.fetch && ui(da(n)), t.history && Jn(pa(n)), t.sentry && n.on("beforeSendEvent", ca(n));
  } };
}, aa = ia;
function ca(e) {
  return function(n) {
    b() === e && $({ category: `sentry.${n.type === "transaction" ? "transaction" : "event"}`, event_id: n.event_id, level: n.level, message: A(n) }, { event: n });
  };
}
function ua(e, t) {
  return function(r) {
    if (b() !== e)
      return;
    let s, o, i = typeof t == "object" ? t.serializeAttribute : void 0, a = typeof t == "object" && typeof t.maxStringLength == "number" ? t.maxStringLength : void 0;
    a && a > ce && (Ie && p.warn(`\`dom.maxStringLength\` cannot exceed ${ce}, but a value of ${a} was configured. Sentry will use ${ce} instead.`), a = ce), typeof i == "string" && (i = [i]);
    try {
      const u = r.event, f = ha(u) ? u.target : u;
      s = gn(f, { keyAttrs: i, maxStringLength: a }), o = Sr(f);
    } catch {
      s = "<unknown>";
    }
    if (s.length === 0)
      return;
    const c = { category: `ui.${r.name}`, message: s };
    o && (c.data = { "ui.component_name": o }), $(c, { event: r.event, name: r.name, global: r.global });
  };
}
function fa(e) {
  return function(n) {
    if (b() !== e)
      return;
    const r = { category: "console", data: { arguments: n.args, logger: "console" }, level: Qo(n.level), message: Et(n.args, " ") };
    if (n.level === "assert")
      if (n.args[0] === false)
        r.message = `Assertion failed: ${Et(n.args.slice(1), " ") || "console.assert"}`, r.data.arguments = n.args.slice(1);
      else
        return;
    $(r, { input: n.args, level: n.level });
  };
}
function la(e) {
  return function(n) {
    if (b() !== e)
      return;
    const { startTimestamp: r, endTimestamp: s } = n, o = n.xhr[V];
    if (!r || !s || !o)
      return;
    const { method: i, url: a, status_code: c, body: u } = o, f = { method: i, url: a, status_code: c }, l = { xhr: n.xhr, input: u, startTimestamp: r, endTimestamp: s }, m = { category: "xhr", data: f, type: "http", level: Xn(c) };
    e.emit("beforeOutgoingRequestBreadcrumb", m, l), $(m, l);
  };
}
function da(e) {
  return function(n) {
    if (b() !== e)
      return;
    const { startTimestamp: r, endTimestamp: s } = n;
    if (s && !(n.fetchData.url.match(/sentry_key/) && n.fetchData.method === "POST"))
      if (n.fetchData.method, n.fetchData.url, n.error) {
        const o = n.fetchData, i = { data: n.error, input: n.args, startTimestamp: r, endTimestamp: s }, a = { category: "fetch", data: o, level: "error", type: "http" };
        e.emit("beforeOutgoingRequestBreadcrumb", a, i), $(a, i);
      } else {
        const o = n.response, i = { ...n.fetchData, status_code: o == null ? void 0 : o.status };
        n.fetchData.request_body_size, n.fetchData.response_body_size, o == null ? void 0 : o.status;
        const a = { input: n.args, response: o, startTimestamp: r, endTimestamp: s }, c = { category: "fetch", data: i, type: "http", level: Xn(i.status_code) };
        e.emit("beforeOutgoingRequestBreadcrumb", c, a), $(c, a);
      }
  };
}
function pa(e) {
  return function(n) {
    if (b() !== e)
      return;
    let r = n.from, s = n.to;
    const o = De(y.location.href);
    let i = r ? De(r) : void 0;
    const a = De(s);
    (i == null ? void 0 : i.path) || (i = o), o.protocol === a.protocol && o.host === a.host && (s = a.relative), o.protocol === i.protocol && o.host === i.host && (r = i.relative), $({ category: "navigation", data: { from: r, to: s } });
  };
}
function ha(e) {
  return !!e && !!e.target;
}
const ma = ["EventTarget", "Window", "Node", "ApplicationCache", "AudioTrackList", "BroadcastChannel", "ChannelMergerNode", "CryptoOperation", "EventSource", "FileReader", "HTMLUnknownElement", "IDBDatabase", "IDBRequest", "IDBTransaction", "KeyOperation", "MediaController", "MessagePort", "ModalWindow", "Notification", "SVGElementInstance", "Screen", "SharedWorker", "TextTrack", "TextTrackCue", "TextTrackList", "WebSocket", "WebSocketWorker", "Worker", "XMLHttpRequest", "XMLHttpRequestEventTarget", "XMLHttpRequestUpload"], ga = "BrowserApiErrors", _a = (e = {}) => {
  const t = { XMLHttpRequest: true, eventTarget: true, requestAnimationFrame: true, setInterval: true, setTimeout: true, unregisterOriginalCallbacks: false, ...e };
  return { name: ga, setupOnce() {
    t.setTimeout && I(y, "setTimeout", cn), t.setInterval && I(y, "setInterval", cn), t.requestAnimationFrame && I(y, "requestAnimationFrame", Ea), t.XMLHttpRequest && "XMLHttpRequest" in y && I(XMLHttpRequest.prototype, "send", Sa);
    const n = t.eventTarget;
    n && (Array.isArray(n) ? n : ma).forEach((s) => ba(s, t));
  } };
}, ya = _a;
function cn(e) {
  return function(...t) {
    const n = t[0];
    return t[0] = G(n, { mechanism: { handled: false, type: `auto.browser.browserapierrors.${N(e)}` } }), e.apply(this, t);
  };
}
function Ea(e) {
  return function(t) {
    return e.apply(this, [G(t, { mechanism: { data: { handler: N(e) }, handled: false, type: "auto.browser.browserapierrors.requestAnimationFrame" } })]);
  };
}
function Sa(e) {
  return function(...t) {
    const n = this;
    return ["onload", "onerror", "onprogress", "onreadystatechange"].forEach((s) => {
      s in n && typeof n[s] == "function" && I(n, s, function(o) {
        const i = { mechanism: { data: { handler: N(o) }, handled: false, type: `auto.browser.browserapierrors.xhr.${s}` } }, a = tt(o);
        return a && (i.mechanism.data.handler = N(a)), G(o, i);
      });
    }), e.apply(this, t);
  };
}
function ba(e, t) {
  var _a3, _b2;
  const r = (_a3 = y[e]) == null ? void 0 : _a3.prototype;
  ((_b2 = r == null ? void 0 : r.hasOwnProperty) == null ? void 0 : _b2.call(r, "addEventListener")) && (I(r, "addEventListener", function(s) {
    return function(o, i, a) {
      try {
        Ia(i) && (i.handleEvent = G(i.handleEvent, { mechanism: { data: { handler: N(i), target: e }, handled: false, type: "auto.browser.browserapierrors.handleEvent" } }));
      } catch {
      }
      return t.unregisterOriginalCallbacks && Ta(this, o, i), s.apply(this, [o, G(i, { mechanism: { data: { handler: N(i), target: e }, handled: false, type: "auto.browser.browserapierrors.addEventListener" } }), a]);
    };
  }), I(r, "removeEventListener", function(s) {
    return function(o, i, a) {
      try {
        const c = i.__sentry_wrapped__;
        c && s.call(this, o, c, a);
      } catch {
      }
      return s.call(this, o, i, a);
    };
  }));
}
function Ia(e) {
  return typeof e.handleEvent == "function";
}
function Ta(e, t, n) {
  e && typeof e == "object" && "removeEventListener" in e && typeof e.removeEventListener == "function" && e.removeEventListener(t, n);
}
const wa = () => ({ name: "BrowserSession", setupOnce() {
  if (typeof y.document > "u") {
    Ie && p.warn("Using the `browserSessionIntegration` in non-browser environments is not supported.");
    return;
  }
  Ht({ ignoreDuration: true }), Wt(), Jn(({ from: e, to: t }) => {
    e !== void 0 && e !== t && (Ht({ ignoreDuration: true }), Wt());
  });
} }), va = "GlobalHandlers", ka = (e = {}) => {
  const t = { onerror: true, onunhandledrejection: true, ...e };
  return { name: va, setupOnce() {
    Error.stackTraceLimit = 50;
  }, setup(n) {
    t.onerror && (Ra(n), un("onerror")), t.onunhandledrejection && (xa(n), un("onunhandledrejection"));
  } };
}, Oa = ka;
function Ra(e) {
  ur((t) => {
    const { stackParser: n, attachStacktrace: r } = Qn();
    if (b() !== e || Kn())
      return;
    const { msg: s, url: o, line: i, column: a, error: c } = t, u = Da(ut(n, c || s, void 0, r, false), o, i, a);
    u.level = "error", Pn(u, { originalException: c, mechanism: { handled: false, type: "auto.browser.global_handlers.onerror" } });
  });
}
function xa(e) {
  lr((t) => {
    const { stackParser: n, attachStacktrace: r } = Qn();
    if (b() !== e || Kn())
      return;
    const s = Na(t), o = ye(s) ? Pa(s) : ut(n, s, void 0, r, true);
    o.level = "error", Pn(o, { originalException: s, mechanism: { handled: false, type: "auto.browser.global_handlers.onunhandledrejection" } });
  });
}
function Na(e) {
  if (ye(e))
    return e;
  try {
    if ("reason" in e)
      return e.reason;
    if ("detail" in e && "reason" in e.detail)
      return e.detail.reason;
  } catch {
  }
  return e;
}
function Pa(e) {
  return { exception: { values: [{ type: "UnhandledRejection", value: `Non-Error promise rejection captured with value: ${String(e)}` }] } };
}
function Da(e, t, n, r) {
  const s = e.exception = e.exception || {}, o = s.values = s.values || [], i = o[0] = o[0] || {}, a = i.stacktrace = i.stacktrace || {}, c = a.frames = a.frames || [], u = r, f = n, l = Ca(t) ?? et();
  return c.length === 0 && c.push({ colno: u, filename: l, function: M, in_app: true, lineno: f }), e;
}
function un(e) {
  Ie && p.log(`Global Handler attached: ${e}`);
}
function Qn() {
  var _a3;
  return ((_a3 = b()) == null ? void 0 : _a3.getOptions()) || { stackParser: () => [], attachStacktrace: false };
}
function Ca(e) {
  if (!(!O(e) || e.length === 0)) {
    if (e.startsWith("data:")) {
      const t = e.match(/^data:([^;]+)/), n = t ? t[1] : "text/javascript", r = e.includes("base64,");
      return `<data:${n}${r ? ",base64" : ""}>`;
    }
    return e.slice(0, 1024);
  }
}
const Aa = () => ({ name: "HttpContext", preprocessEvent(e) {
  var _a3;
  if (!y.navigator && !y.location && !y.document)
    return;
  const t = mi(), n = { ...t.headers, ...(_a3 = e.request) == null ? void 0 : _a3.headers };
  e.request = { ...t, ...e.request, headers: n };
} }), La = "cause", Ma = 5, Fa = "LinkedErrors", $a = (e = {}) => {
  const t = e.limit || Ma, n = e.key || La;
  return { name: Fa, preprocessEvent(r, s, o) {
    const i = o.getOptions();
    Vo(at, i.stackParser, n, t, r, s);
  } };
}, Ua = $a;
function Ba() {
  return ja() ? (Ie && z(() => {
    console.error("[Sentry] You cannot use Sentry.init() in a browser extension, see: https://docs.sentry.io/platforms/javascript/best-practices/browser-extensions/");
  }), true) : false;
}
function ja() {
  var _a3, _b2;
  if (typeof y.window > "u")
    return false;
  const e = y;
  if (e.nw || !((_b2 = (_a3 = e.chrome || e.browser) == null ? void 0 : _a3.runtime) == null ? void 0 : _b2.id))
    return false;
  const n = et(), r = ["chrome-extension", "moz-extension", "ms-browser-extension", "safari-web-extension"];
  return !(y === y.top && r.some((o) => n.startsWith(`${o}://`)));
}
function Ha(e) {
  return [Ho(), $o(), ya(), aa(), Oa(), Ua(), ni(), Aa(), wa()];
}
function Wa(e = {}) {
  const t = !e.skipBrowserExtensionCheck && Ba(), n = { ...e, enabled: t ? false : e.enabled, stackParser: ar(e.stackParser || sa), integrations: io({ integrations: e.integrations, defaultIntegrations: e.defaultIntegrations == null ? Ha() : e.defaultIntegrations }), transport: e.transport || Gi };
  return wo(Oi, n);
}
const Ga = async (e) => {
  if (e.url && e.status === "complete") {
    const t = await fetch(e.url).then((r) => r.blob());
    return { base64: await new Promise((r, s) => {
      const o = new FileReader();
      o.onloadend = () => r(o.result), o.onerror = s, o.readAsDataURL(t);
    }), type: t.type, name: qa(e.url) };
  }
}, qa = (e) => {
  var _a3;
  return e ? ((_a3 = decodeURIComponent(e).split("/").pop()) == null ? void 0 : _a3.replace(/\s/g, "_")) || "unknown_filename" : "";
};
var Te = ((e) => (e.hideShortcut = "hideShortcut", e.tabsWithSidePanelOpen = "tabsWithSidePanelOpen", e.sessionToken = "sessionToken", e))(Te || {});
const za = async () => {
  const e = await chrome.storage.local.get();
  Object.keys(e).forEach((t) => {
    Object.values(Te).includes(t) || chrome.storage.local.remove(t);
  });
}, ft = async (e) => {
  console.log("removing tabId from storage", e);
  const { tabsWithSidePanelOpen: t = [] } = await chrome.storage.local.get("tabsWithSidePanelOpen");
  await chrome.storage.local.set({ tabsWithSidePanelOpen: t.filter((n) => n !== e) });
}, Ya = async (e) => {
  console.log("adding tabId to storage", e);
  const { tabsWithSidePanelOpen: t = [] } = await chrome.storage.local.get("tabsWithSidePanelOpen");
  await chrome.storage.local.set({ tabsWithSidePanelOpen: [.../* @__PURE__ */ new Set([e, ...t])].slice(0, 100) });
};
Wa({ dsn: "https://79e291028ce4473f0a7237b34537193f@o280468.ingest.us.sentry.io/4510323157499909", sendDefaultPii: true });
self.addEventListener("error", (e) => {
  it(e.error || new Error(e.message));
});
self.addEventListener("unhandledrejection", (e) => {
  it(e.reason);
});
(_b = (_a2 = chrome.sidePanel) == null ? void 0 : _a2.setPanelBehavior) == null ? void 0 : _b.call(_a2, { openPanelOnActionClick: false }).catch((e) => console.warn("setPanelBehavior unavailable:", e));
za();
chrome.runtime.onConnect.addListener((e) => {
  if (e.name.startsWith("sidepanel-")) {
    const t = Number(e.name.split("-").at(-1));
    e.onDisconnect.addListener(async () => {
      await ft(t);
    });
  }
});
chrome.tabs.onCreated.addListener(async (e) => {
  await lt(e);
});
let Xe = null;
chrome.tabs.onUpdated.addListener((e, t, n) => {
  if (t.url)
    switch (new URL(t.url).searchParams.get("gptw")) {
      case "onboarding":
        Xe = e;
        break;
    }
});
chrome.runtime.onMessage.addListener(async (e, t, n) => {
  var _a3, _b2;
  const r = (_a3 = t == null ? void 0 : t.tab) == null ? void 0 : _a3.id;
  if (!r)
    return console.error("\u274C tabId not found");
  if (e.action)
    switch (console.log("message", e), e.action) {
      case "fetchLocalPDF":
        return (t == null ? void 0 : t.tab) ? chrome.runtime.sendMessage({ tabId: r, localPDF: await Ga(t.tab) }) : void 0;
      case "checkIfExtensionPinned":
        return chrome.runtime.sendMessage({ tabId: r, isExtensionPinned: await Va() });
      case "getTabId":
        return ((_b2 = t == null ? void 0 : t.tab) == null ? void 0 : _b2.id) ? (n(r), await lt(t.tab)) : void 0;
      case "toggleSidePanel":
        return await Ja({ tabId: r, windowId: e.windowId });
      case "closeSidePanel":
        return await dt({ tabId: r });
      case "openSidePanel":
        return await we({ tabId: r, windowId: e.windowId });
      case "setShortcutVisibility":
        return await Xa({ tabId: r, hideShortcut: e.payload.hideShortcut });
      case "getIsShortcutHidden":
        return await Ka({ tabId: r });
      case "checkOnboarding":
        n(!!Xe), Xe = null;
        return;
      default:
        console.error("\u274C Unknown action:", e.action);
    }
});
const lt = async (e) => {
  await ft(e.id), await chrome.sidePanel.setOptions({ path: `sidePanel.html?loadedAt=${Date.now()}`, tabId: e.id, enabled: true }).catch((t) => console.error(t));
}, Xa = async ({ tabId: e, hideShortcut: t }) => (await chrome.storage.local.set({ hideShortcut: t }), chrome.runtime.sendMessage({ tabId: e, isShortcutHidden: t })), Ka = async ({ tabId: e }) => {
  const { hideShortcut: t = false } = await chrome.storage.local.get("hideShortcut");
  return chrome.runtime.sendMessage({ tabId: e, isShortcutHidden: t });
}, Va = async () => (await chrome.action.getUserSettings()).isOnToolbar;
chrome.runtime.onInstalled.addListener((e) => {
  e.reason === "install" && chrome.tabs.create({ url: "https://app.gpt.space/firstSteps" }), chrome.tabs.query({}).then((t) => t.forEach((n) => lt(n)));
});
chrome.runtime.setUninstallURL("https://docs.google.com/forms/d/e/1FAIpQLSdX5y9WU6EiLy1B18jTI-XcyK1uAI9u_LZr5n89SB3BvwnskQ/viewform", () => {
  chrome.runtime.lastError ? console.log("Error setting uninstall URL: " + chrome.runtime.lastError.message) : console.log("Uninstall URL set.");
});
chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.create({ id: "openSidePanel", title: "Open GPT Workspace", contexts: ["all"] });
});
(_c = chrome.contextMenus) == null ? void 0 : _c.onClicked.addListener(async (e, t) => {
  e.menuItemId === "openSidePanel" && await we({ tabId: t.id, windowId: t.windowId });
});
try {
  chrome.runtime.onUpdateAvailable.addListener((e) => {
    console.log("details.version", e == null ? void 0 : e.version), chrome.runtime.reload();
  });
} catch (e) {
  console.error("\u274C AUTOMATICALLY UPDATE EXTENSION Error: ", e);
}
chrome.action.onClicked.addListener(async (e) => {
  console.log("action onClicked", e), we({ tabId: e.id, windowId: e.windowId });
  const { tabsWithSidePanelOpen: t = [] } = await chrome.storage.local.get(Te.tabsWithSidePanelOpen);
  if (t.includes(e.id))
    return dt({ tabId: e.id });
});
const we = async ({ tabId: e, windowId: t }) => {
  try {
    await chrome.sidePanel.open({ tabId: e, windowId: t }), await Ya(e);
  } catch (n) {
    console.warn("openSidePanel failed:", n);
  }
}, dt = async ({ tabId: e }) => {
  try {
    await chrome.sidePanel.setOptions({ tabId: e, enabled: false }), await chrome.sidePanel.setOptions({ tabId: e, enabled: true }), await ft(e);
  } catch (t) {
    console.warn("closeSidePanel failed:", t);
  }
}, Ja = async ({ tabId: e, windowId: t }) => {
  we({ tabId: e, windowId: t });
  const { tabsWithSidePanelOpen: n = [] } = await chrome.storage.local.get(Te.tabsWithSidePanelOpen);
  if (n.includes(e))
    return dt({ tabId: e });
};
