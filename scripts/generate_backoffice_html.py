from __future__ import annotations

from html import escape
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "OUPUT" / "BACKOFFICE"
ASSETS = OUT / "assets"
TODAY = "2026-04-20"

SECTIONS = [
    ("dashboard", "대시보드"),
    ("categories", "카테고리 관리"),
    ("items", "품목 관리"),
    ("products", "상품 관리"),
    ("display", "전시 관리"),
    ("reviews", "리뷰 관리"),
    ("qna", "Q&A 관리"),
    ("settings", "운영 설정"),
]

PAGES = [
    {"section": "dashboard", "slug": "operating-dashboard", "title": "운영 대시보드", "kind": "dashboard"},
    {"section": "dashboard", "slug": "alerts-detail", "title": "운영 알림 상세", "kind": "queue"},
    {"section": "categories", "slug": "category-list", "title": "카테고리 관리", "kind": "list"},
    {"section": "categories", "slug": "category-form", "title": "카테고리 등록/수정", "kind": "form"},
    {"section": "categories", "slug": "category-attribute-templates", "title": "카테고리 속성 템플릿 관리", "kind": "workspace"},
    {"section": "categories", "slug": "category-display-settings", "title": "카테고리별 전시 설정", "kind": "workspace"},
    {"section": "items", "slug": "item-list", "title": "품목 목록", "kind": "list"},
    {"section": "items", "slug": "item-form", "title": "품목 등록/수정", "kind": "form"},
    {"section": "items", "slug": "item-detail", "title": "품목 상세", "kind": "detail"},
    {"section": "items", "slug": "item-product-creation", "title": "품목별 상품 생성", "kind": "form"},
    {"section": "products", "slug": "product-list", "title": "상품 목록", "kind": "list"},
    {"section": "products", "slug": "product-create", "title": "상품 등록", "kind": "form"},
    {"section": "products", "slug": "product-detail", "title": "상품 상세", "kind": "detail"},
    {"section": "products", "slug": "product-basic-info", "title": "기본 정보 관리", "kind": "workspace"},
    {"section": "products", "slug": "product-specs", "title": "추가 정보 관리", "kind": "workspace"},
    {"section": "products", "slug": "product-sales-info", "title": "판매 정보 관리", "kind": "workspace"},
    {"section": "products", "slug": "product-benefits", "title": "할인/혜택 관리", "kind": "workspace"},
    {"section": "products", "slug": "product-images", "title": "이미지 관리", "kind": "workspace"},
    {"section": "products", "slug": "product-options-inventory", "title": "옵션/재고 관리", "kind": "workspace"},
    {"section": "products", "slug": "product-description", "title": "상세 정보 관리", "kind": "workspace"},
    {"section": "products", "slug": "product-related", "title": "관련 상품 관리", "kind": "workspace"},
    {"section": "products", "slug": "product-visibility", "title": "아이콘 관리", "kind": "workspace"},
    {"section": "products", "slug": "product-guide", "title": "이용 안내 관리", "kind": "workspace"},
    {"section": "products", "slug": "product-seo", "title": "SEO 설정", "kind": "workspace"},
    {"section": "products", "slug": "product-history", "title": "상품 변경 이력", "kind": "history"},
    {"section": "products", "slug": "product-bulk-operations", "title": "상품 일괄 관리", "kind": "bulk"},
    {"section": "display", "slug": "display-group-list", "title": "전시 그룹 목록", "kind": "list"},
    {"section": "display", "slug": "display-group-detail", "title": "전시 그룹 상세", "kind": "detail"},
    {"section": "display", "slug": "merchandising", "title": "상품 진열 관리", "kind": "workspace"},
    {"section": "display", "slug": "recommendations", "title": "추천 상품 관리", "kind": "workspace"},
    {"section": "display", "slug": "badges-tags", "title": "배지/태그 관리", "kind": "workspace"},
    {"section": "reviews", "slug": "review-list", "title": "리뷰 목록", "kind": "list"},
    {"section": "reviews", "slug": "review-detail", "title": "리뷰 상세", "kind": "detail"},
    {"section": "reviews", "slug": "review-moderation", "title": "리뷰 노출/블라인드 관리", "kind": "workspace"},
    {"section": "reviews", "slug": "review-replies", "title": "리뷰 답변 관리", "kind": "workspace"},
    {"section": "reviews", "slug": "review-reports", "title": "신고 리뷰 처리", "kind": "queue"},
    {"section": "reviews", "slug": "best-reviews", "title": "베스트 리뷰 관리", "kind": "workspace"},
    {"section": "reviews", "slug": "review-settings", "title": "리뷰 운영 설정", "kind": "settings"},
    {"section": "qna", "slug": "qna-list", "title": "Q&A 목록", "kind": "list"},
    {"section": "qna", "slug": "qna-detail", "title": "Q&A 상세", "kind": "detail"},
    {"section": "qna", "slug": "qna-answer-form", "title": "답변 등록/수정", "kind": "form"},
    {"section": "qna", "slug": "qna-pending-queue", "title": "답변 대기 관리", "kind": "queue"},
    {"section": "qna", "slug": "qna-privacy-masking", "title": "공개/비공개 및 마스킹 관리", "kind": "workspace"},
    {"section": "qna", "slug": "qna-settings", "title": "Q&A 운영 설정", "kind": "settings"},
    {"section": "settings", "slug": "brand-management", "title": "브랜드 관리", "kind": "workspace"},
    {"section": "settings", "slug": "attribute-management", "title": "속성/스펙 항목 관리", "kind": "workspace"},
    {"section": "settings", "slug": "template-management", "title": "공통 템플릿 관리", "kind": "workspace"},
    {"section": "settings", "slug": "product-visibility-settings", "title": "상품 노출 정책 설정", "kind": "settings"},
    {"section": "settings", "slug": "review-policy-settings", "title": "리뷰 정책 설정", "kind": "settings"},
    {"section": "settings", "slug": "qna-policy-settings", "title": "Q&A 정책 설정", "kind": "settings"},
    {"section": "settings", "slug": "admin-role-management", "title": "운영자 권한 관리", "kind": "settings"},
]

PAGE_BY_SLUG = {page["slug"]: page for page in PAGES}

PRODUCT_TAB_SLUGS = {
    "product-detail",
    "product-basic-info",
    "product-specs",
    "product-sales-info",
    "product-benefits",
    "product-images",
    "product-options-inventory",
    "product-description",
    "product-related",
    "product-visibility",
    "product-guide",
    "product-seo",
}

SIDEBAR_HIDDEN_SLUGS = {
    "category-form",
    "item-form",
    "item-detail",
    "item-product-creation",
    "product-create",
    *PRODUCT_TAB_SLUGS,
    "display-group-detail",
    "review-detail",
    "qna-detail",
    "qna-answer-form",
}

ACTIVE_PARENT_SLUG = {
    "category-form": "category-list",
    "item-form": "item-list",
    "item-detail": "item-list",
    "item-product-creation": "item-list",
    "product-create": "product-list",
    **{slug: "product-list" for slug in PRODUCT_TAB_SLUGS},
    "display-group-detail": "display-group-list",
    "review-detail": "review-list",
    "qna-detail": "qna-list",
    "qna-answer-form": "qna-list",
}

STYLE = """
:root{--bg:#f3f5f7;--panel:#fff;--muted:#f7f9fb;--ink:#18212b;--sub:#5f6b78;--line:#dde4eb;--line2:#c5ced8;--nav:#141b23;--navsub:#b3bec9;--accent:#2563eb;--accentbg:#eef4ff;--ok:#0f766e;--warn:#b45309;--danger:#b91c1c;--shadow:0 14px 36px rgba(18,24,33,.08)}*{box-sizing:border-box}html,body{margin:0;padding:0;font-family:Inter,"Segoe UI",Arial,sans-serif;background:var(--bg);color:var(--ink)}a{text-decoration:none;color:inherit}body{min-width:1200px}.shell{display:grid;grid-template-columns:280px 1fr;min-height:100vh}.side{background:var(--nav);color:var(--navsub);padding:20px 16px;position:sticky;top:0;height:100vh;overflow:auto}.brand{padding:8px 10px 18px;border-bottom:1px solid rgba(255,255,255,.08);margin-bottom:18px}.brand h1{margin:0 0 6px;font-size:18px;color:#fff}.brand p{margin:0;font-size:12px;line-height:1.6}.group{margin-bottom:18px}.group h2{margin:0 0 8px;padding:0 10px;font-size:11px;text-transform:uppercase;letter-spacing:.08em;color:#7f8d9c}.nav{display:block;padding:10px 12px;margin:2px 0;border-radius:8px;font-size:13px;line-height:1.45}.nav:hover{background:rgba(255,255,255,.06)}.nav.active{background:rgba(255,255,255,.12);color:#fff}.main{padding:24px}.topbar,.hero,.card,.icard{background:var(--panel);border:1px solid var(--line);border-radius:8px;box-shadow:var(--shadow)}.topbar{display:flex;align-items:center;justify-content:space-between;padding:14px 18px;margin-bottom:16px}.topbar .search{display:flex;gap:10px;align-items:center}.pill,.status,.chip,.tab{display:inline-flex;align-items:center;gap:6px;padding:6px 10px;border-radius:999px;font-size:12px;border:1px solid var(--line2);background:#fff}.status.ok{color:var(--ok);background:#ecfdf5;border-color:#bbf7d0}.status.warn{color:var(--warn);background:#fff7ed;border-color:#fed7aa}.status.danger{color:var(--danger);background:#fef2f2;border-color:#fecaca}.hero{padding:22px;display:grid;gap:14px}.crumb{font-size:12px;color:var(--sub)}.hero h1{margin:0;font-size:28px;line-height:1.2}.hero p{margin:0;color:var(--sub);font-size:15px;line-height:1.7;max-width:980px}.hero-head,.hero-foot,.actions,.chips,.tabs{display:flex;flex-wrap:wrap;gap:10px;align-items:center}.btn,.tablink{display:inline-flex;align-items:center;justify-content:center;border-radius:8px;border:1px solid var(--line2);padding:10px 14px;background:#fff;font-size:13px;font-weight:600}.btn.primary{background:var(--accent);border-color:var(--accent);color:#fff}.btn.ghost{background:var(--muted)}.chip{background:var(--muted)}.grid{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:16px;margin-top:16px}.card{padding:18px}.s12{grid-column:span 12}.s8{grid-column:span 8}.s7{grid-column:span 7}.s6{grid-column:span 6}.s5{grid-column:span 5}.s4{grid-column:span 4}.card h2{margin:0 0 12px;font-size:16px}.card h3{margin:0 0 8px;font-size:14px}.card p{margin:0;color:var(--sub);font-size:14px;line-height:1.7}.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}.stat{display:block;border:1px solid var(--line);border-radius:8px;background:var(--muted);padding:14px}.stat label{display:block;font-size:12px;color:var(--sub);margin-bottom:8px}.stat strong{display:block;font-size:22px;margin-bottom:4px}.stat span{font-size:12px;color:var(--sub)}.stack{display:grid;gap:12px}.split2,.split3,.split4{display:grid;gap:12px}.split2{grid-template-columns:repeat(2,minmax(0,1fr))}.split3{grid-template-columns:repeat(3,minmax(0,1fr))}.split4{grid-template-columns:repeat(4,minmax(0,1fr))}.field,.module,.mini-card{border:1px solid var(--line);border-radius:8px;padding:14px;background:var(--muted)}.field label,.module label,.mini-card label{display:block;font-size:12px;color:var(--sub);margin-bottom:6px}.field strong,.module strong,.mini-card strong{display:block;font-size:14px}.field em,.module em,.mini-card em{display:block;font-style:normal;font-size:12px;color:var(--sub);margin-top:6px;line-height:1.6}.checklist,.feed,.kv,.timeline{margin:0;padding:0;list-style:none}.checklist li,.feed li,.timeline li{padding:10px 0;border-bottom:1px solid var(--line);font-size:13px;line-height:1.65}.kv li{display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-bottom:1px solid var(--line);font-size:13px}.kv span{color:var(--sub)}table{width:100%;border-collapse:collapse;font-size:13px}thead th{text-align:left;background:var(--muted);color:var(--sub);font-weight:600;padding:12px 10px;border-bottom:1px solid var(--line)}tbody td{padding:12px 10px;border-bottom:1px solid var(--line);vertical-align:top;line-height:1.6}.mini-link{color:var(--accent);font-weight:600}.index{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:20px}.icard{padding:18px;display:block}.icard h3{margin:0 0 8px;font-size:17px}.icard p{margin:0;color:var(--sub);font-size:13px;line-height:1.7}.icard ul{margin:12px 0 0;padding-left:18px;color:var(--sub);font-size:13px;line-height:1.8}.rail{display:grid;gap:16px}.caption{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:12px}.caption small{font-size:12px;color:var(--sub)}
"""

STYLE += """
.search-panel{display:grid;gap:0}.search-row{display:grid;grid-template-columns:180px 1fr;min-height:56px;border-top:1px solid var(--line)}.search-row:first-child{border-top:0}.search-label{padding:16px;background:var(--muted);font-size:13px;font-weight:700}.search-value{padding:10px 14px;display:flex;flex-wrap:wrap;gap:10px;align-items:center}.input,.select,.datebox{height:34px;border:1px solid var(--line2);border-radius:6px;background:#fff;padding:0 10px;font-size:13px;color:var(--ink)}.input{min-width:180px}.select{min-width:140px}.datebox{min-width:132px}.radio,.check{display:inline-flex;align-items:center;gap:6px;font-size:13px;color:var(--ink)}.search-actions{display:flex;justify-content:center;padding:18px 0 10px;border-top:1px solid var(--line)}.toolbar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;margin:14px 0}.toolbar-left,.toolbar-right,.bulk-actions,.table-actions,.tabset{display:flex;flex-wrap:wrap;gap:8px;align-items:center}.muted{font-size:13px;color:var(--sub)}.count-strong{font-weight:700;color:var(--danger)}.small-btn{display:inline-flex;align-items:center;justify-content:center;height:32px;padding:0 12px;border:1px solid var(--line2);border-radius:6px;background:#fff;font-size:12px;font-weight:600}.small-btn.dark{background:#4b5563;color:#fff;border-color:#4b5563}.small-btn.primary{background:var(--accent);border-color:var(--accent);color:#fff}.admin-table thead th{background:#eef2f6;font-size:12px}.admin-table .center{text-align:center}.thumb{width:44px;height:44px;border-radius:6px;border:1px solid var(--line);background:linear-gradient(135deg,#ddd,#f8fafc);display:flex;align-items:center;justify-content:center;font-size:11px;color:var(--sub);font-weight:700}.name-cell{display:grid;gap:4px}.name-cell strong{font-size:13px}.name-cell span{font-size:12px;color:var(--sub)}.status-stack{display:grid;gap:4px;font-size:12px}.divider{height:1px;background:var(--line);margin:16px 0}.tabs-nav{display:flex;flex-wrap:wrap;gap:0;border-bottom:1px solid var(--line);background:#fff}.tabs-nav a{padding:14px 18px;border-right:1px solid var(--line);font-size:13px;font-weight:700;background:#f8fafc}.tabs-nav a.active{background:#fff;color:var(--accent)}.tab-card{padding:0}.tab-panel{padding:18px}.section-table{width:100%;border-collapse:collapse}.section-table th{width:220px;background:var(--muted);font-size:13px;padding:14px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}.section-table td{padding:14px;border-bottom:1px solid var(--line);vertical-align:top}.hint{margin-top:8px;font-size:12px;color:var(--sub);line-height:1.6}.category-picker{display:grid;grid-template-columns:180px repeat(4,1fr) 160px;gap:8px;align-items:stretch}.pick-col{border:1px solid var(--line);border-radius:6px;min-height:108px;background:#fff;padding:10px;font-size:13px}.pick-action{display:flex;align-items:center;justify-content:center}.mini-table{width:100%;border-collapse:collapse}.mini-table th,.mini-table td{padding:10px 12px;border-bottom:1px solid var(--line);font-size:13px}.sticky-save{position:sticky;bottom:16px;display:flex;justify-content:flex-end;margin-top:16px}.save-box{display:flex;gap:8px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:8px;padding:10px 12px;box-shadow:var(--shadow)}.tab-note{display:grid;gap:10px}.tag{display:inline-flex;align-items:center;height:24px;padding:0 8px;border-radius:999px;background:var(--accentbg);color:var(--accent);font-size:11px;font-weight:700}.spacer-top{margin-top:14px}
"""

STYLE += """
.godo-category-page{background:#fff;border:1px solid var(--line);border-radius:8px;box-shadow:var(--shadow);padding:0;overflow:hidden}.godo-category-header{position:sticky;top:0;z-index:5;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:18px 22px;background:#fff;border-bottom:1px solid var(--line)}.godo-category-header h1{margin:6px 0 0;font-size:24px}.godo-crumb{font-size:12px;color:var(--sub)}.godo-red{background:#ef4444;border-color:#ef4444;color:#fff}.godo-toolbar{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:14px 18px;border-bottom:1px solid var(--line);background:#fafafa}.godo-layout{display:grid;grid-template-columns:330px minmax(0,1fr);gap:18px;padding:18px}.category-create-actions{display:flex;gap:8px;margin-bottom:10px}.category-panel{border:1px solid var(--line2);background:#f7f7f7}.category-panel-menu{display:flex;align-items:center;gap:8px;height:42px;padding:0 10px;border-bottom:1px solid var(--line2);background:#eee}.tree-icon{width:20px;height:20px;border:1px solid #999;background:#fff;display:inline-flex;align-items:center;justify-content:center;font-size:11px}.tree-tool{width:24px;height:24px;border:1px solid var(--line2);border-radius:4px;background:#fff;font-size:11px;display:inline-flex;align-items:center;justify-content:center;color:#4b5563}.category-tree{background:#fff;min-height:560px;padding:12px;overflow:auto}.category-tree ul{list-style:none;margin:0;padding-left:18px}.category-tree>ul{padding-left:0}.category-tree li{font-size:13px;line-height:2.15;position:relative}.category-tree li::before{content:"";position:absolute;left:-10px;top:13px;width:8px;border-top:1px solid #c8cdd2}.tree-node{display:inline-flex;align-items:center;gap:6px;padding:2px 8px;border-radius:4px}.tree-node::before{content:"▸";font-size:10px;color:#77808a}.tree-node.open::before{content:"▾"}.tree-node.leaf::before{content:"•"}.tree-node.active{background:#e8f1ff;color:#1458d9;font-weight:700}.tree-code{font-size:11px;color:#8a94a0}.category-detail-info{min-width:0}.table-title{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:0 0 8px;padding:11px 0 9px;border-bottom:2px solid #6b7280;font-size:15px;font-weight:800}.table-title .help{font-size:12px;font-weight:500;color:#2563eb}.table-title .depth-toggle{display:flex;gap:6px;align-items:center}.godo-table{width:100%;border-collapse:collapse;margin-bottom:18px;border-top:1px solid var(--line2)}.godo-table th{width:170px;background:#f5f5f5;border:1px solid var(--line);padding:12px;text-align:left;font-size:13px;vertical-align:middle}.godo-table td{border:1px solid var(--line);padding:10px 12px;font-size:13px;vertical-align:middle}.godo-table .require::after{content:" *";color:#ef4444}.godo-inline{display:flex;flex-wrap:wrap;gap:8px;align-items:center}.godo-input,.godo-select{height:32px;border:1px solid var(--line2);border-radius:4px;background:#fff;padding:0 9px;font-size:13px}.godo-input.wide{width:260px}.godo-input.full{width:100%}.filebox{display:inline-flex;align-items:center;gap:0}.filebox .filebtn{height:30px;border:1px solid #9ca3af;background:#6b7280;color:#fff;padding:0 10px;border-radius:4px 0 0 4px;font-size:12px}.filebox .filename{height:30px;width:180px;border:1px solid var(--line2);border-left:0;background:#fff;border-radius:0 4px 4px 0}.notice-info{margin-top:8px;color:#607080;font-size:12px;line-height:1.65}.notice-danger{margin-top:6px;color:#b91c1c;font-size:12px}.godo-theme-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}.recommend-table .no-data{text-align:center;color:var(--sub);padding:22px}.editor-tabs{display:flex;align-items:center;border-bottom:1px solid var(--line);margin-bottom:0}.editor-tabs a{padding:10px 14px;border:1px solid var(--line);border-bottom:0;background:#f8fafc;font-size:12px;font-weight:700}.editor-tabs a.active{background:#fff;color:#2563eb}.editor-tabs label{margin-left:12px;font-size:12px}.editor-box{height:230px;border:1px solid var(--line);border-top:0;background:linear-gradient(#fff,#fafafa);padding:16px;color:#6b7280;font-size:13px;line-height:1.7}.seo-code{float:right}.info-box{margin:0 18px 18px;border:1px solid #d7e2ef;background:#f8fbff;border-radius:8px;padding:16px}.info-box h3{margin:0 0 10px;font-size:16px}.info-box p{margin:6px 0;color:#506070;font-size:13px;line-height:1.7}.floating-save{position:fixed;right:28px;bottom:28px;display:flex;flex-direction:column;gap:8px;z-index:20}.floating-save .small-btn{box-shadow:var(--shadow)}.category-mobile-note{display:none}@media(max-width:1400px){.godo-layout{grid-template-columns:300px minmax(0,1fr)}.godo-theme-grid{grid-template-columns:1fr}} 
"""


def out_path(page: dict[str, str]) -> Path:
    return OUT / page["section"] / f'{page["slug"]}.html'


def href(current: dict[str, str] | None, slug: str) -> str:
    target = out_path(PAGE_BY_SLUG[slug])
    base = OUT if current is None else out_path(current).parent
    return os.path.relpath(target, base).replace("\\", "/")


def asset_href(current: dict[str, str] | None, name: str) -> str:
    base = OUT if current is None else out_path(current).parent
    return os.path.relpath(ASSETS / name, base).replace("\\", "/")


def nav_groups() -> list[tuple[str, list[dict[str, str]]]]:
    return [(label, [p for p in PAGES if p["section"] == key and p["slug"] not in SIDEBAR_HIDDEN_SLUGS]) for key, label in SECTIONS]


def html_page(title: str, body: str, stylesheet: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <link rel="stylesheet" href="{escape(stylesheet)}">
</head>
<body>
{body}
</body>
</html>
"""


SECTION_LABEL = dict(SECTIONS)

SECTION_METRICS = {
    "dashboard": [("운영 상품", "1,284", "판매중 943 / 숨김 57"), ("답변 대기 Q&A", "14", "24시간 초과 3건"), ("신고 리뷰", "6", "우선 검토 필요"), ("수정 필요 페이지", "11", "상세정보/이미지 누락")],
    "categories": [("전체 카테고리", "86", "노출중 71"), ("템플릿 연결", "142", "속성 누락 4"), ("전시 배너", "19", "예약 시작 2"), ("최근 수정", "27", "금일 변경 기준")],
    "items": [("전체 품목", "412", "운영중 391"), ("연결 상품", "1,284", "품목당 평균 3.1개"), ("신규 품목", "8", "최근 7일"), ("공통정보 미완성", "12", "이미지/스펙 보강 필요")],
    "products": [("전체 상품", "1,284", "판매중 943"), ("품절 임박", "37", "안전재고 5개 이하"), ("비노출 상품", "57", "정책/검수 이슈"), ("리뷰 10건 이상", "286", "상세 개편 우선 대상")],
    "display": [("전시 그룹", "24", "메인/카테고리/기획전"), ("진열 상품", "618", "수동 진열 184"), ("추천 규칙", "39", "자동 룰 21"), ("배지 세트", "17", "기간 배지 5")],
    "reviews": [("전체 리뷰", "42,318", "금일 신규 186"), ("답변 미작성", "214", "우선 답변 32"), ("신고 리뷰", "6", "블라인드 검토"), ("베스트 후보", "41", "평점 4.8 이상")],
    "qna": [("전체 문의", "13,271", "금일 신규 37"), ("답변 대기", "14", "24시간 초과 3"), ("마스킹 필요", "5", "개인정보 포함"), ("비공개 요청", "9", "전환 검수 필요")],
    "settings": [("운영 브랜드", "67", "숨김 4"), ("속성 사전", "318", "중복 후보 12"), ("공통 템플릿", "23", "사용중 18"), ("운영 계정", "29", "권한 변경 2건")],
}


def purpose_for(page: dict[str, str]) -> str:
    section = SECTION_LABEL[page["section"]]
    kind = page["kind"]
    if kind == "list":
        return f"{section} 영역에서 운영자가 조건 검색, 상태 점검, 일괄 액션을 수행하는 기준 목록 화면."
    if kind == "form":
        return f"{page['title']} 화면에서 등록값 검증, 저장 전 점검, 공개 여부 결정을 한 번에 처리하는 입력 화면."
    if kind == "detail":
        return f"{page['title']}의 현재 상태, 연결 리소스, 운영 이력을 한 화면에서 파악하는 상세 허브."
    if kind == "queue":
        return f"{page['title']}에서 우선 처리 대상, SLA 초과 건, 민감 이슈를 큐 중심으로 관리하는 화면."
    if kind == "settings":
        return f"{page['title']}에서 운영 기본값, 노출 정책, 자동화 규칙, 예외 조건을 관리하는 정책 화면."
    if kind == "history":
        return f"{page['title']}에서 수정 주체, 변경 전후 값, 배포 반영 여부를 추적하는 감사 화면."
    if kind == "bulk":
        return f"{page['title']}에서 대량 변경 작업을 예약하고 검증 결과와 실패 사유를 함께 확인하는 작업 화면."
    if kind == "dashboard":
        return "상품, 리뷰, Q&A 운영 전체 현황을 요약하고 긴급 이슈로 바로 진입하는 메인 화면."
    return f"{page['title']}에서 실무 운영자가 실제로 사용하는 구성 블록과 연결 데이터를 다루는 작업 화면."


def hero_actions(page: dict[str, str]) -> list[tuple[str, str]]:
    mapping = {
        "dashboard": [("알림 상세", "alerts-detail"), ("상품 목록", "product-list"), ("리뷰 목록", "review-list")],
        "categories": [("카테고리 관리", "category-list"), ("속성 템플릿", "category-attribute-templates"), ("전시 설정", "category-display-settings")],
        "items": [("품목 목록", "item-list"), ("품목 등록", "item-form"), ("상품 생성", "item-product-creation")],
        "products": [("상품 목록", "product-list"), ("상품 등록", "product-create"), ("변경 이력", "product-history")],
        "display": [("전시 그룹", "display-group-list"), ("진열 관리", "merchandising"), ("추천 상품", "recommendations")],
        "reviews": [("리뷰 목록", "review-list"), ("답변 관리", "review-replies"), ("신고 처리", "review-reports")],
        "qna": [("Q&A 목록", "qna-list"), ("답변 대기", "qna-pending-queue"), ("운영 설정", "qna-settings")],
        "settings": [("브랜드 관리", "brand-management"), ("템플릿 관리", "template-management"), ("권한 관리", "admin-role-management")],
    }
    return mapping[page["section"]]


def badges_for(page: dict[str, str]) -> list[tuple[str, str]]:
    if page["kind"] in {"history", "bulk"}:
        return [("운영 작업", "ok"), ("실행 로그 포함", "warn")]
    if page["kind"] == "queue":
        return [("우선 처리 필요", "danger"), ("SLA 모니터링", "warn")]
    if page["kind"] == "settings":
        return [("정책 반영형", "ok"), ("변경 영향 확인", "warn")]
    return [("운영중", "ok"), ("실데이터 기준 구성", "warn")]


def metrics_for(page: dict[str, str]) -> list[tuple[str, str, str]]:
    metrics = SECTION_METRICS[page["section"]]
    if page["slug"] == "product-detail":
        return [("판매 상태", "판매중", "노출중 / 구매 가능"), ("재고 합계", "428", "안전재고 60"), ("리뷰 평점", "4.7", "리뷰 186건"), ("Q&A 미답변", "2", "최근 6시간 내 유입")]
    if page["slug"] == "review-detail":
        return [("평점", "5점", "사진 리뷰"), ("신고 상태", "검토중", "중복 신고 2건"), ("답변 상태", "미작성", "담당 MD 지정"), ("노출 상태", "노출중", "자동 노출 룰 적용")]
    if page["slug"] == "qna-detail":
        return [("문의 상태", "답변 대기", "작성 후 18시간"), ("공개 여부", "비공개", "마스킹 적용"), ("연결 상품", "1건", "상품 상세 바로가기"), ("민감도", "보통", "개인정보 없음")]
    return metrics


def filters_for(page: dict[str, str]) -> list[tuple[str, str, str]]:
    specific = {
        "category-list": [("검색어", "카테고리명 / 코드", "예: 딸기"), ("노출 여부", "노출 / 숨김", "기본값: 전체"), ("사용 여부", "사용 / 중지", "운영중 카테고리만"), ("깊이", "대/중/소", "2뎁스 중심"), ("정렬", "정렬순 / 수정일", "트리 순서 우선"), ("담당자", "콘텐츠MD / 상품MD", "최근 수정 담당")],
        "item-list": [("검색어", "품목명 / 품종 / 산지", "예: 설향"), ("품목", "딸기 / 망고 / 참외", "복수 선택"), ("대표 카테고리", "과일", "품목 기준"), ("사용 상태", "사용 / 중지", "비활성 품목 포함"), ("연결 상품 수", "1개 이하 / 2개 이상", "확장 필요 탐색"), ("정렬", "최근 수정일", "내림차순")],
        "product-list": [("검색어", "상품명 / 상품코드 / SKU", "예: FR-ST-001"), ("카테고리", "과일 > 딸기", "복수 선택"), ("판매 상태", "판매중 / 품절 / 종료", "판매중 우선"), ("노출 상태", "노출 / 숨김 / 예약", "예약 시작 포함"), ("리뷰 조건", "리뷰 10건 이상", "상세 개선 대상"), ("정렬", "최근 수정일 / 판매량", "최근 수정일 우선")],
        "display-group-list": [("검색어", "전시 그룹명 / 코드", "메인 홈 추천"), ("전시 위치", "메인 / 카테고리 / 기획전", "복수 선택"), ("운영 상태", "운영중 / 예약 / 종료", "운영중 우선"), ("자동화 여부", "수동 / 자동", "수동 진열 확인"), ("담당 조직", "콘텐츠팀 / 상품팀", "공동 운영"), ("정렬", "최근 수정일", "최신 우선")],
        "review-list": [("검색어", "리뷰 내용 / 작성자 / 상품명", "키워드 포함"), ("평점", "1~5점", "1~2점 우선 확인"), ("답변 상태", "미작성 / 작성완료", "미작성 우선"), ("신고 여부", "신고 있음 / 없음", "신고 리뷰 분리"), ("노출 상태", "노출 / 블라인드", "정책 위반 확인"), ("정렬", "등록일 / 신고수", "최신 우선")],
        "qna-list": [("검색어", "질문 내용 / 상품명 / 작성자", "예: 보관 방법"), ("답변 상태", "답변 대기 / 완료", "대기 우선"), ("공개 여부", "공개 / 비공개", "비공개 포함"), ("민감 정보", "마스킹 필요 / 정상", "개인정보 점검"), ("카테고리", "상품 문의 / 배송 전 문의", "상품 문의 중심"), ("정렬", "등록일 / 경과시간", "경과시간 우선")],
    }
    return specific.get(page["slug"], [("검색어", f"{page['title']} 기준 키워드", "부분일치"), ("상태", "운영 / 대기 / 중지", "기본값: 전체"), ("담당자", "운영 담당자 선택", "최근 작업자 기준"), ("기간", "최근 7일 / 30일", "최근 30일"), ("연결조건", "연관 상품 / 리뷰 / Q&A", "실무 연결 확인"), ("정렬", "최근 수정일", "내림차순")])


def form_groups_for(page: dict[str, str]) -> list[tuple[str, list[tuple[str, str]]]]:
    specific = {
        "category-form": [("기본 정보", [("상위 카테고리", "과일"), ("카테고리명", "딸기"), ("카테고리 코드", "FR-FRUIT-ST"), ("정렬 순서", "120")]), ("노출/사용 설정", [("사용 여부", "사용"), ("노출 여부", "노출"), ("상단 배너 연결", "있음"), ("검색 노출 키워드", "딸기, 설향, 새벽배송")]), ("메타 정보", [("SEO 타이틀", "제철 딸기 추천"), ("SEO 설명", "산지/품종/중량별 필터 제공"), ("대표 이미지", "category-strawberry.jpg"), ("운영 메모", "제철 과일 큐레이션 유지")])],
        "item-form": [("품목 기본값", [("품목명", "설향 딸기"), ("품종", "설향"), ("대표 카테고리", "과일 > 딸기"), ("산지", "충남 논산")]), ("공통 콘텐츠", [("공통 이미지", "6장 연결"), ("공통 스펙", "품종/산지/중량/당도"), ("공통 설명", "신선식품 템플릿 1종 적용"), ("사용 여부", "사용")]), ("상품 파생 기준", [("중량 파생", "500g / 1kg / 2kg"), ("포장 파생", "일반 / 선물"), ("SKU 접두어", "FR-ST"), ("자동 생성 규칙", "중량 옵션 기준")])],
        "product-create": [("판매 기본", [("품목 연결", "설향 딸기"), ("상품명", "프리미엄 설향 딸기 1kg"), ("상품코드", "FR-ST-001"), ("산지", "충남 논산")]), ("가격/구매 정보", [("정상가", "39,900원"), ("판매가", "30,900원"), ("구매 제한", "회원 1인 5개"), ("판매 기간", "제철 기간 판매")]), ("노출/콘텐츠", [("카테고리", "과일 > 딸기"), ("대표 이미지", "4장 업로드"), ("상세 템플릿", "신선 과일형"), ("즉시 공개 여부", "검수 후 공개")])],
        "item-product-creation": [("파생 생성 조건", [("기준 품목", "설향 딸기"), ("옵션 축", "중량 / 포장"), ("생성 대상", "6개 조합"), ("중복 SKU 검사", "실행")]), ("상품별 차등값", [("판매가 가산", "2kg +27,100원"), ("대표 이미지 세트", "중량별 연결"), ("옵션명 규칙", "중량 > 포장"), ("노출 시작", "일괄 즉시")]), ("사전 검증", [("카테고리 속성 충족", "완료"), ("필수 이미지 충족", "완료"), ("상세정보 누락", "1건 경고"), ("재고 초기값", "0 또는 수동 입력")])],
        "qna-answer-form": [("문의 요약", [("질문 유형", "보관/배송 문의"), ("연결 상품", "프리미엄 설향 딸기 1kg"), ("문의자", "mimi88"), ("등록일", "2026-04-19 14:21")]), ("답변 작성", [("답변 템플릿", "보관/손질 안내"), ("답변 채널", "상품 상세 Q&A"), ("공개 여부", "비공개 유지"), ("내부 메모", "신선도 보상 가능성")]), ("검수/저장", [("민감 정보 점검", "완료"), ("금칙어 점검", "완료"), ("임시저장", "가능"), ("발행 후 알림", "사용")])],
    }
    return specific.get(page["slug"], [("핵심 입력값", [("운영 기준값", "필수 입력"), ("상태값", "운영중"), ("연결 정보", "연관 화면 참조"), ("담당자", "지정 가능")]), ("검증 항목", [("필수값 검사", "저장 전 수행"), ("중복 검사", "코드/명칭 기준"), ("노출 영향도", "하위 화면 반영"), ("이력 기록", "자동 저장")]), ("저장 옵션", [("임시저장", "가능"), ("승인 요청", "선택"), ("즉시 반영", "권한자만"), ("변경 사유", "입력 필수")])])


def modules_for(page: dict[str, str]) -> list[tuple[str, str, str]]:
    slug = page["slug"]
    if slug == "category-attribute-templates":
        return [("속성 그룹 관리", "크기/재질/용량 그룹을 카테고리 단위로 연결", "필수/선택, 입력 타입, 노출 순서"), ("검증 규칙", "필수값 누락과 단위 불일치를 저장 전에 차단", "숫자 범위, 옵션 중복, 길이 제한"), ("템플릿 미리보기", "상품 등록 화면에서 어떻게 보이는지 즉시 확인", "PC/모바일 입력 폼 미리보기"), ("변경 영향 확인", "기존 상품 218개에 반영될 항목 계산", "즉시 반영 / 신규만 반영") ]
    if slug == "category-display-settings":
        return [("카테고리 상단 영역", "배너, 추천 문구, 대표 필터 블록 관리", "예약 공개와 종료 시점 설정"), ("상품 정렬 기본값", "인기순/최신순/낮은가격순 기본 정렬 지정", "품절 상품 후순위 처리"), ("추천 존", "카테고리별 MD 추천 상품 연결", "최대 12개, 수동 우선"), ("카드 구성", "뱃지, 혜택 문구, 썸네일 비율 정책 관리", "목록/모바일 상세 동시 적용") ]
    if slug in {"merchandising", "recommendations", "badges-tags"}:
        return [("대상 세트", "전시 그룹별 진열 대상과 우선순위 관리", "수동/자동 혼합 가능"), ("노출 규칙", "기간, 재고, 리뷰 수, 평점 조건으로 노출 제어", "예외 상품 수동 고정"), ("미리보기", "메인/카테고리/기획전 위치별 결과 확인", "디바이스별 카드 개수"), ("작업 로그", "누가 언제 순서를 바꿨는지 기록", "되돌리기 기준점 제공") ]
    if slug in {"product-basic-info", "product-sales-info", "product-specs", "product-description", "product-images", "product-options-inventory", "product-visibility"}:
        return [("현재 운영값", "실판매/노출에 반영되는 현재 값을 요약", "즉시 반영 여부 표기"), ("수정 입력 영역", "상품별 예외값과 기본값 상속 관계를 구분", "변경 전후 비교"), ("검증/주의사항", "필수 누락, 이미지 비율, 옵션 조합 오류 점검", "정책 위반 사전 차단"), ("연결 화면", "리뷰, Q&A, 전시, 변경 이력으로 즉시 이동", "운영 허브 역할") ]
    if slug in {"review-moderation", "review-replies", "best-reviews", "brand-management", "attribute-management", "template-management"}:
        return [("운영 대상", "리뷰/브랜드/속성/템플릿 목록을 조건별로 그룹화", "담당자별 분배"), ("업무 액션", "노출 전환, 답변 작성, 템플릿 적용, 브랜드 상태 변경", "권한별 버튼 차등"), ("검수 기준", "정책 위반, 정보 누락, 품질 기준 초과 여부 확인", "사전 경고 노출"), ("연결 데이터", "상품/카테고리/전시 영향 범위를 즉시 확인", "상세 링크 제공") ]
    if slug == "qna-privacy-masking":
        return [("민감정보 탐지", "전화번호, 주소, 이메일 패턴 자동 탐지", "수동 치환 예외 관리"), ("공개 전환 정책", "답변 완료 후 공개 전환 여부와 예외 조건 관리", "상품별 상이 정책 허용"), ("운영자 확인", "마스킹 전 원문 접근 권한과 사유 입력 관리", "감사 로그 자동 기록"), ("처리 결과", "마스킹 적용 전후 비교와 사용자 노출 결과 확인", "즉시 미리보기") ]
    return [("운영 블록", "목록과 상세 사이를 잇는 실무 작업 영역", "바로 실행 가능한 액션"), ("연결 정보", "연관 상품/카테고리/리뷰/Q&A 표시", "하위 화면 즉시 이동"), ("검증 상태", "저장 전 확인해야 할 항목 정리", "오류와 경고 분리"), ("최근 변경", "최근 수정자와 영향 범위 요약", "감사 추적 가능") ]


def detail_summary_for(page: dict[str, str]) -> list[tuple[str, str]]:
    specific = {
        "item-detail": [("품목명", "설향 딸기"), ("품종", "설향"), ("대표 카테고리", "과일 > 딸기"), ("연결 상품", "6개"), ("공통 이미지", "6장"), ("최근 수정", "2026-04-20 09:14 / 김MD")],
        "product-detail": [("상품명", "프리미엄 설향 딸기 1kg"), ("상품코드", "FR-ST-001"), ("판매가", "30,900원"), ("노출 상태", "노출중"), ("재고", "124"), ("최근 수정", "2026-04-20 11:26 / 운영자 박")],
        "display-group-detail": [("전시 그룹명", "메인 홈 히어로 추천"), ("그룹 코드", "DP-MAIN-HERO"), ("진열 상품 수", "12개"), ("운영 방식", "수동 + 자동"), ("예약 기간", "2026-04-20 ~ 2026-05-05"), ("최근 수정", "2026-04-19 18:30 / 콘텐츠팀")],
        "review-detail": [("작성자", "mimi88"), ("연결 상품", "프리미엄 설향 딸기 1kg"), ("평점", "5점"), ("리뷰 유형", "포토 리뷰"), ("신고 수", "2건"), ("등록일", "2026-04-18 21:05")],
        "qna-detail": [("작성자", "cook77"), ("연결 상품", "프리미엄 설향 딸기 1kg"), ("문의 유형", "보관/손질"), ("답변 상태", "대기"), ("공개 여부", "비공개"), ("등록일", "2026-04-19 14:21")],
    }
    return specific.get(page["slug"], [("기준명", page["title"]), ("상태", "운영중"), ("연결 건수", "12건"), ("담당자", "운영자 지정"), ("최근 수정", TODAY), ("비고", "영향 범위 확인 필요")])


def table_for(page: dict[str, str]) -> tuple[list[str], list[list[str]]]:
    specific = {
        "category-list": (["카테고리", "코드", "노출", "사용", "하위 수", "최근 수정", "관리"], [["과일 > 딸기", "FR-FRUIT-ST", "노출", "사용", "8", "2026-04-20 10:11", "수정"], ["과일 > 망고", "FR-FRUIT-MG", "노출", "사용", "6", "2026-04-18 15:42", "전시 설정"], ["기획전 > 오늘출발", "EV-TODAY", "숨김", "사용", "24", "2026-04-17 09:03", "복구"]]),
        "item-list": (["품목명", "품종", "대표 카테고리", "연결 상품", "사용 상태", "최근 수정", "관리"], [["설향 딸기", "설향", "과일 > 딸기", "6개", "사용", "2026-04-20 09:14", "상세"], ["제주 애플망고", "애플망고", "과일 > 망고", "4개", "사용", "2026-04-19 16:40", "수정"], ["성주 참외", "로열과", "과일 > 참외", "5개", "중지", "2026-04-15 13:10", "재개"]]),
        "product-list": (["상품명", "상품코드", "카테고리", "판매/노출", "리뷰/Q&A", "재고", "최근 수정", "관리"], [["프리미엄 설향 딸기 1kg", "FR-ST-001", "과일 > 딸기", "판매중 / 노출", "247 / 7", "124", "2026-04-20 11:26", "상세"], ["제주 애플망고 선물세트 2kg", "FR-MG-014", "과일 > 망고", "판매중 / 예약", "89 / 13", "62", "2026-04-20 10:04", "노출 설정"], ["성주 참외 혼합 3kg", "FR-CI-008", "과일 > 참외", "품절 / 노출", "51 / 5", "0", "2026-04-18 17:32", "재판매 검토"]]),
        "display-group-list": (["전시 그룹", "위치", "운영 방식", "진열 상품", "상태", "최근 수정", "관리"], [["메인 홈 제철 과일 추천", "메인 홈", "수동+자동", "12개", "운영중", "2026-04-19 18:30", "상세"], ["딸기 카테고리 추천", "카테고리", "수동", "18개", "운영중", "2026-04-20 09:12", "진열 관리"], ["주간 특가 기획전", "기획전", "자동", "24개", "예약", "2026-04-18 12:05", "추천 룰"]]),
        "review-list": (["리뷰 요약", "상품", "평점", "답변", "신고", "노출", "등록일", "관리"], [["'신선하고 포장도 꼼꼼해요'", "프리미엄 설향 딸기 1kg", "5", "미작성", "2", "노출", "2026-04-20 08:31", "상세"], ["'당도가 기대보다 낮아요'", "제주 애플망고 선물세트 2kg", "2", "작성완료", "0", "노출", "2026-04-19 19:45", "노출 검토"], ["'배송은 느렸지만 과일은 만족'", "성주 참외 혼합 3kg", "4", "미작성", "1", "검토중", "2026-04-19 15:11", "답변"]]),
        "qna-list": (["문의 요약", "상품", "답변 상태", "공개", "민감정보", "경과시간", "등록일", "관리"], [["'며칠 안에 먹어야 하나요?'", "프리미엄 설향 딸기 1kg", "답변 대기", "비공개", "정상", "18시간", "2026-04-19 14:21", "답변"], ["'회사 주소로 새벽배송 가능?'", "제주 애플망고 선물세트 2kg", "답변 완료", "비공개", "마스킹 필요", "5시간", "2026-04-20 07:12", "마스킹"], ["'선물포장 문구 동봉되나요?'", "주간 특가 기획전 상품", "답변 대기", "공개", "정상", "29시간", "2026-04-19 03:02", "우선 처리"]]),
        "product-history": (["시각", "작업자", "변경 항목", "변경 전", "변경 후", "반영 상태"], [["2026-04-20 11:26", "운영자 박", "판매가", "199,000원", "189,000원", "반영 완료"], ["2026-04-20 11:19", "콘텐츠 김", "상세 상단 배너", "기존 봄 프로모션", "5월 신상 배너", "반영 완료"], ["2026-04-19 17:42", "MD 최", "노출 상태", "예약", "노출", "반영 완료"]]),
        "product-bulk-operations": (["작업명", "대상 수", "작업 유형", "실행자", "상태", "실행 시각", "결과"], [["5월 제철과일 노출 전환", "84개", "노출 상태 변경", "콘텐츠 김", "완료", "2026-04-20 07:30", "실패 2"], ["딸기 시즌 가격 보정", "31개", "판매가 수정", "MD 최", "검증중", "2026-04-20 11:10", "미리보기"], ["리뷰 0건 상품 배지 제거", "56개", "배지 일괄 해제", "운영자 박", "예약", "2026-04-21 02:00", "대기"]]),
        "review-reports": (["리뷰", "신고 사유", "신고 수", "현재 상태", "담당자", "경과", "관리"], [["'광고 같아요'", "광고성 문구", "3", "검토중", "리뷰 운영팀", "5시간", "상세"], ["'욕설 포함'", "비속어", "2", "임시 블라인드", "리뷰 운영팀", "1시간", "재노출 검토"], ["'사진 도용 의심'", "저작권", "1", "접수", "법무 검토", "20분", "증빙 요청"]]),
        "qna-pending-queue": (["문의", "상품", "경과시간", "우선순위", "민감도", "담당자", "관리"], [["며칠 안에 먹어야 하나요?", "프리미엄 설향 딸기 1kg", "18시간", "보통", "정상", "김MD", "답변"], ["당도는 몇 브릭스인가요?", "제주 애플망고 선물세트 2kg", "26시간", "높음", "정상", "미배정", "즉시 처리"], ["회사 주소로 새벽배송 가능?", "성주 참외 혼합 3kg", "29시간", "높음", "마스킹 필요", "박운영", "마스킹 후 답변"]]),
    }
    return specific.get(page["slug"], (["항목", "분류", "상태", "담당자", "최근 수정", "관리"], [[page["title"], SECTION_LABEL[page["section"]], "운영중", "운영자 박", TODAY, "보기"], ["연결 데이터", "실무 블록", "점검 필요", "김MD", "2026-04-19", "수정"], ["정책 적용 결과", "자동화", "정상", "시스템", "2026-04-18", "로그"]]))


def checklist_for(page: dict[str, str]) -> list[str]:
    specific = {
        "product-list": ["리뷰 10건 이상인데 상세 상단 USP가 비어 있는 상품 확인", "품절 임박이면서 메인 추천에 걸린 상품 우선 점검", "예약 노출 상품의 시작 시간이 기획전 일정과 맞는지 확인"],
        "product-create": ["필수 이미지 4장, 썸네일 비율, ALT 문구 입력 여부 확인", "카테고리 속성 필수값 누락 없이 저장되는지 확인", "즉시 공개 전 리뷰/Q&A 연결 정책과 배지 설정 검토"],
        "review-list": ["1~2점 리뷰와 신고 리뷰를 먼저 확인", "답변 미작성 24시간 초과 건 우선 배정", "블라인드 전환 시 사유 텍스트가 남는지 확인"],
        "qna-pending-queue": ["24시간 초과 문의를 상단에 고정", "개인정보 포함 질문은 답변 전 마스킹 수행", "비공개 전환 사유와 원문 접근 로그 기록"],
    }
    return specific.get(page["slug"], ["권한 필요한 액션인지 먼저 확인", "저장 전 연결 화면 영향 범위 점검", "수정 후 최근 활동과 감사 로그에 기록되는지 확인"])


def activity_for(page: dict[str, str]) -> list[str]:
    feeds = {
        "products": ["11:26 운영자 박이 판매가를 189,000원으로 수정", "10:04 콘텐츠 김이 예약 노출 시작 시간을 조정", "09:31 시스템이 품절 임박 상품 7건을 감지"],
        "reviews": ["11:12 리뷰 운영팀이 신고 리뷰 1건을 임시 블라인드", "10:48 김MD가 베스트 리뷰 후보 3건을 승인", "09:55 답변 미작성 리뷰 12건이 담당자별로 재배정"],
        "qna": ["11:03 박운영이 비공개 문의 1건을 마스킹 처리", "10:20 김MD가 답변 템플릿을 수정", "08:41 SLA 24시간 초과 문의 3건 알림 발송"],
    }
    return feeds.get(page["section"], ["10:55 운영자가 기본값을 수정", "09:40 연관 데이터 검증 작업 실행", "08:20 시스템 배치가 상태값을 동기화"])


# RENDER_HELPERS


def card(title: str, inner: str, span: str = "s12", note: str = "") -> str:
    caption = f'<div class="caption"><h2>{escape(title)}</h2><small>{escape(note)}</small></div>' if note else f"<h2>{escape(title)}</h2>"
    return f'<section class="card {span}">{caption}{inner}</section>'


def render_sidebar(current: dict[str, str]) -> str:
    blocks = []
    active_slug = ACTIVE_PARENT_SLUG.get(current["slug"], current["slug"])
    for label, pages in nav_groups():
        links = []
        for page in pages:
            active = " active" if page["slug"] == active_slug else ""
            links.append(f'<a class="nav{active}" href="{href(current, page["slug"])}">{escape(page["title"])}</a>')
        blocks.append(f'<div class="group"><h2>{escape(label)}</h2>{"".join(links)}</div>')
    return f"""<aside class="side">
      <div class="brand">
        <h1>Commerce Backoffice</h1>
        <p>상품, 카테고리, 품목, 전시, 리뷰, Q&amp;A 운영을 실제 백오피스 화면처럼 확인하는 정적 산출물</p>
      </div>
      {''.join(blocks)}
    </aside>"""


def render_topbar(current: dict[str, str]) -> str:
    return f"""<div class="topbar">
      <div class="search">
        <span class="pill">환경: 운영 시뮬레이션</span>
        <span class="pill">기준일: {TODAY}</span>
        <span class="pill">권한: 카탈로그 운영자</span>
      </div>
      <div class="search">
        <span class="status ok">동기화 정상</span>
        <span class="status warn">검토 필요 3건</span>
        <a class="btn ghost" href="{href(current, current['slug'])}">현재 화면 새로보기</a>
      </div>
    </div>"""


def render_hero(current: dict[str, str]) -> str:
    actions = hero_actions(current)
    buttons = [f'<a class="btn primary" href="{href(current, actions[0][1])}">{escape(actions[0][0])}</a>']
    buttons += [f'<a class="btn" href="{href(current, slug)}">{escape(label)}</a>' for label, slug in actions[1:]]
    tags = "".join([f'<span class="status {kind}">{escape(label)}</span>' for label, kind in badges_for(current)])
    return f"""<section class="hero">
      <div class="crumb">Backoffice / {escape(SECTION_LABEL[current["section"]])}</div>
      <div class="hero-head">
        <h1>{escape(current["title"])}</h1>
        {tags}
      </div>
      <p>{escape(purpose_for(current))}</p>
      <div class="hero-foot">
        <div class="actions">{''.join(buttons)}</div>
      </div>
    </section>"""


def render_stats(page: dict[str, str]) -> str:
    items = []
    for label, value, note in metrics_for(page):
        items.append(f'<a class="stat" href="#panel-table"><label>{escape(label)}</label><strong>{escape(value)}</strong><span>{escape(note)}</span></a>')
    return card("핵심 현황", f'<div class="stats">{"".join(items)}</div>', "s12")


def render_fields(title: str, rows: list[tuple[str, str, str]], span: str, note: str) -> str:
    items = []
    for label, value, desc in rows:
        items.append(f'<div class="field"><label>{escape(label)}</label><strong>{escape(value)}</strong><em>{escape(desc)}</em></div>')
    return card(title, f'<div class="split2">{"".join(items)}</div>', span, note)


def render_form_groups(page: dict[str, str]) -> str:
    blocks = []
    for group, rows in form_groups_for(page):
        cells = "".join([f'<div class="field"><label>{escape(k)}</label><strong>{escape(v)}</strong></div>' for k, v in rows])
        blocks.append(f'<div class="module"><label>{escape(group)}</label><div class="split2">{cells}</div></div>')
    return card("입력 그룹", f'<div class="stack">{"".join(blocks)}</div>', "s8", "실제 저장 전 검증 대상")


def render_modules(page: dict[str, str], span: str = "s8") -> str:
    blocks = []
    for name, desc, detail in modules_for(page):
        blocks.append(f'<div class="module"><label>{escape(name)}</label><strong>{escape(desc)}</strong><em>{escape(detail)}</em></div>')
    return card("운영 작업 블록", f'<div class="stack">{"".join(blocks)}</div>', span, "페이지 내부 실제 업무 단위")


def render_summary(page: dict[str, str]) -> str:
    rows = "".join([f"<li><span>{escape(k)}</span><strong>{escape(v)}</strong></li>" for k, v in detail_summary_for(page)])
    return card("상태 요약", f'<ul class="kv">{rows}</ul>', "s5")


def table_action_slug(page: dict[str, str], action_label: str) -> str:
    by_slug = {
        "category-list": "category-form",
        "item-list": "item-detail",
        "display-group-list": "display-group-detail",
        "review-list": "review-detail",
        "qna-list": "qna-detail",
    }
    if page["slug"] == "category-list" and "전시" in action_label:
        return "category-display-settings"
    if page["slug"] == "qna-list" and ("답변" in action_label or "우선" in action_label):
        return "qna-answer-form"
    return by_slug.get(page["slug"], hero_actions(page)[0][1])


def render_table(page: dict[str, str], title: str = "업무 데이터", note: str = "실제 운영 데이터 예시") -> str:
    headers, rows = table_for(page)
    thead = "".join([f"<th>{escape(head)}</th>" for head in headers])
    body_rows = []
    for row in rows:
        cols = []
        for idx, col in enumerate(row):
            if idx == len(row) - 1:
                cols.append(f'<td><a class="mini-link" href="{href(page, table_action_slug(page, str(col)))}">{escape(col)}</a></td>')
            else:
                cols.append(f"<td>{escape(col)}</td>")
        body_rows.append(f"<tr>{''.join(cols)}</tr>")
    table = f'<table><thead><tr>{thead}</tr></thead><tbody>{"".join(body_rows)}</tbody></table>'
    return card(title, table, "s12", note).replace('<section class="card s12">', '<section id="panel-table" class="card s12">', 1)


def render_checklist(page: dict[str, str]) -> str:
    items = "".join([f"<li>{escape(line)}</li>" for line in checklist_for(page)])
    return card("운영 체크리스트", f'<ul class="checklist">{items}</ul>', "s4")


def render_activity(page: dict[str, str]) -> str:
    items = "".join([f"<li>{escape(line)}</li>" for line in activity_for(page)])
    return card("최근 활동", f'<ul class="feed">{items}</ul>', "s4")


def render_related(page: dict[str, str]) -> str:
    related = hero_actions(page) + [(PAGE_BY_SLUG[p["slug"]]["title"], p["slug"]) for p in PAGES if p["section"] == page["section"] and p["slug"] != page["slug"] and p["slug"] not in SIDEBAR_HIDDEN_SLUGS][:2]
    links = "".join([f'<a class="btn ghost" href="{href(page, slug)}">{escape(label)}</a>' for label, slug in related[:5]])
    return card("연결 화면", f'<div class="actions">{links}</div>', "s4")


def render_policy(page: dict[str, str]) -> str:
    rows = [
        ("저장 승인", "권한자 승인 후 반영"),
        ("즉시 반영 범위", "현재 상품/리뷰/Q&A 및 연결 화면"),
        ("예외 처리", "개별 화면에서 override 가능"),
        ("감사 로그", "수정자, 시각, 변경 전후 자동 기록"),
    ]
    kv = "".join([f"<li><span>{escape(k)}</span><strong>{escape(v)}</strong></li>" for k, v in rows])
    return card("정책/가드레일", f'<ul class="kv">{kv}</ul>', "s4")


def render_product_list_admin(page: dict[str, str]) -> str:
    search_rows = [
        ("검색어", '<select class="select"><option>상품명</option><option>상품코드</option><option>SKU</option></select><input class="input" value="에어프라이어">'),
        ("기간검색", '<select class="select"><option>등록일</option><option>수정일</option></select><input class="datebox" value="2026-03-01"><span>~</span><input class="datebox" value="2026-04-20"><a class="small-btn" href="#">오늘</a><a class="small-btn" href="#">7일</a><a class="small-btn" href="#">1개월</a><a class="small-btn dark" href="#">전체</a>'),
        ("카테고리", '<select class="select"><option>1차 카테고리</option><option selected>주방가전</option></select><select class="select"><option>2차 카테고리</option><option selected>에어프라이어</option></select><label class="check"><input type="checkbox" checked> 품절 제외</label>'),
        ("판매/노출", '<label class="radio"><input type="radio" checked> 판매중</label><label class="radio"><input type="radio"> 일시중지</label><label class="radio"><input type="radio"> 종료</label><span class="muted">|</span><label class="check"><input type="checkbox" checked> PC 노출</label><label class="check"><input type="checkbox" checked> 모바일 노출</label>'),
    ]
    search_html = "".join([f'<div class="search-row"><div class="search-label">{label}</div><div class="search-value">{inner}</div></div>' for label, inner in search_rows])
    summary = '<span class="muted">검색 <span class="count-strong">13개</span> / 전체 <span class="count-strong">1,284개</span> / 품절 37개 / PC 노출 1,227개 / 모바일 노출 1,198개 / 미노출 57개</span>'
    bulk = '<div class="bulk-actions"><a class="small-btn dark" href="#">상품 노출/판매 수정</a><a class="small-btn dark" href="#">메인상품 진열수정</a><a class="small-btn" href="#">분류관리</a><a class="small-btn" href="#">수정일변경</a><a class="small-btn" href="#">품절처리</a><a class="small-btn" href="#">선택 복사</a><a class="small-btn" href="#">선택 삭제</a></div>'
    rows = [
        ("13", "P-240318-118", "9L", "테팔 듀얼존 에어프라이어 9L 블랙", "듀얼존 / 9L / 블랙", "189,000원", "PC 노출함<br>모바일 노출함", "PC 판매함<br>모바일 판매함", "428", "2026-04-20<br>2026-04-20"),
        ("12", "P-240318-119", "7L", "테팔 듀얼존 에어프라이어 7L 크림", "듀얼존 / 7L / 크림", "169,000원", "PC 예약노출<br>모바일 예약노출", "PC 판매함<br>모바일 판매함", "73", "2026-04-20<br>2026-04-20"),
        ("11", "P-240401-021", "12L", "필립스 오븐형 에어프라이어 12L", "오븐형 / 12L", "259,000원", "PC 노출안함<br>모바일 노출안함", "PC 판매안함<br>모바일 판매안함", "0", "2026-04-18<br>2026-04-18"),
    ]
    body_rows = []
    for no, code, thumb, name, sub, price, expose, sale, stock, dates in rows:
        body_rows.append(
            "<tr>"
            f'<td class="center"><input type="checkbox"></td>'
            f'<td class="center">{no}</td>'
            f'<td class="center">{code}</td>'
            f'<td class="center"><div class="thumb">{thumb}</div></td>'
            f'<td><div class="name-cell"><strong>{name}</strong><span>{sub}</span></div></td>'
            f'<td class="center">{price}</td>'
            f'<td class="center"><div class="status-stack">{expose}</div></td>'
            f'<td class="center"><div class="status-stack">{sale}</div></td>'
            f'<td class="center">{stock}</td>'
            f'<td class="center">{dates}</td>'
            f'<td class="center"><a class="small-btn" href="{href(page, "product-detail")}">수정</a></td>'
            "</tr>"
        )
    table = (
        '<table class="admin-table"><thead><tr>'
        '<th class="center" style="width:42px"><input type="checkbox"></th>'
        '<th class="center" style="width:60px">번호</th>'
        '<th class="center" style="width:120px">상품코드</th>'
        '<th class="center" style="width:70px">이미지</th>'
        '<th>상품명</th>'
        '<th class="center" style="width:110px">판매가</th>'
        '<th class="center" style="width:150px">노출상태</th>'
        '<th class="center" style="width:150px">판매상태</th>'
        '<th class="center" style="width:70px">재고</th>'
        '<th class="center" style="width:120px">등록/수정일</th>'
        '<th class="center" style="width:80px">수정</th>'
        f'</tr></thead><tbody>{"".join(body_rows)}</tbody></table>'
    )
    return "".join([
        card("상품 검색", f'<div class="search-panel">{search_html}<div class="search-actions"><a class="btn primary" href="#">검색</a></div></div>', "s12"),
        f'<div class="toolbar s12"><div class="toolbar-left">{summary}</div><div class="toolbar-right"><select class="select"><option>등록일 ↓</option><option>수정일 ↓</option></select><select class="select"><option>10개 보기</option><option>30개 보기</option><option>50개 보기</option></select></div></div>',
        card("일괄 액션", bulk, "s12", "선택한 상품에만 적용"),
        card("상품 리스트", table, "s12", "테이블 중심 운영 화면"),
    ])


def product_tab_links(page: dict[str, str]) -> list[tuple[str, str]]:
    return [
        ("노출설정", "product-detail"),
        ("기본정보", "product-basic-info"),
        ("추가정보", "product-specs"),
        ("판매정보", "product-sales-info"),
        ("할인/혜택", "product-benefits"),
        ("옵션설정", "product-options-inventory"),
        ("이미지", "product-images"),
        ("상세정보", "product-description"),
        ("관련상품", "product-related"),
        ("아이콘", "product-visibility"),
        ("이용안내", "product-guide"),
        ("SEO 설정", "product-seo"),
    ]


def render_product_tabs(page: dict[str, str]) -> str:
    active_label_by_slug = {
        "product-detail": "노출설정",
        "product-basic-info": "기본정보",
        "product-specs": "추가정보",
        "product-sales-info": "판매정보",
        "product-benefits": "할인/혜택",
        "product-options-inventory": "옵션설정",
        "product-images": "이미지",
        "product-description": "상세정보",
        "product-related": "관련상품",
        "product-visibility": "아이콘",
        "product-guide": "이용안내",
        "product-seo": "SEO 설정",
    }
    active_label = active_label_by_slug.get(page["slug"], "노출설정")
    tabs = []
    for label, slug in product_tab_links(page):
        active = "active" if label == active_label else ""
        tabs.append(f'<a class="{active}" href="{href(page, slug)}">{label}</a>')
    return f'<div class="tabs-nav">{"".join(tabs)}</div>'


def render_product_detail_admin(page: dict[str, str]) -> str:
    category_picker = (
        '<div class="category-picker">'
        '<div class="pick-col"><strong>카테고리 선택</strong><div class="hint">대표 카테고리와 추가 연결 카테고리를 함께 설정합니다.</div><div class="spacer-top"><a class="small-btn" href="#">카테고리 일괄선택</a></div></div>'
        '<div class="pick-col">가전/리빙<br>주방가전<br>생활가전<br>홈데코</div>'
        '<div class="pick-col">에어프라이어<br>오븐/토스터<br>청소기</div>'
        '<div class="pick-col">듀얼존 에어프라이어<br>오븐형 에어프라이어</div>'
        '<div class="pick-col">9L / 7L / 12L</div>'
        f'<div class="pick-action"><a class="btn primary" href="{href(page, "product-detail")}">선택</a></div>'
        '</div>'
    )
    selected_categories = (
        '<table class="mini-table"><thead><tr><th style="width:120px">대표설정</th><th>연결된 카테고리</th><th style="width:120px">카테고리 코드</th><th style="width:100px">연결해제</th></tr></thead>'
        '<tbody><tr><td class="center"><label class="radio"><input type="radio" checked> 대표</label></td><td>주방가전 &gt; 에어프라이어 &gt; 듀얼존</td><td class="center">004</td><td class="center"><a class="small-btn" href="#">삭제</a></td></tr>'
        '<tr><td class="center"><label class="radio"><input type="radio"> 선택</label></td><td>기획전 &gt; 주간 특가 &gt; 주방가전</td><td class="center">871</td><td class="center"><a class="small-btn" href="#">삭제</a></td></tr></tbody></table>'
        '<div class="hint"><label class="check"><input type="checkbox"> 상단 고정진열 적용</label> 체크 시 선택된 모든 카테고리의 쇼핑몰 상품 페이지 최상단에 진열됩니다.</div>'
    )
    settings_table = (
        '<table class="section-table">'
        '<tr><th>카테고리 연결</th><td>'
        f'{category_picker}'
        '<div class="divider"></div>'
        f'{selected_categories}'
        '</td></tr>'
        '<tr><th>노출 및 판매상태 설정</th><td>'
        '<div class="split2">'
        '<div class="field"><label>PC쇼핑몰 노출상태</label><strong><label class="radio"><input type="radio" checked> 노출함</label> <label class="radio"><input type="radio"> 노출안함</label></strong></div>'
        '<div class="field"><label>PC쇼핑몰 판매상태</label><strong><label class="radio"><input type="radio" checked> 판매함</label> <label class="radio"><input type="radio"> 판매안함</label></strong></div>'
        '</div>'
        '<div class="hint">상품은 노출 상태, 판매 가능 상태, 재고 상태가 모두 충족되어야 실제 구매가 가능합니다.</div>'
        '</td></tr>'
        '<tr><th>메인상품 진열 상태</th><td>'
        '<div class="split2">'
        '<div class="field"><label>PC쇼핑몰</label><strong><label class="check"><input type="checkbox" checked> 베스트상품</label> <label class="check"><input type="checkbox"> 추천상품</label> <label class="check"><input type="checkbox" checked> 인기상품</label></strong></div>'
        '<div class="field"><label>모바일쇼핑몰</label><strong><label class="check"><input type="checkbox"> 베스트상품</label> <label class="check"><input type="checkbox" checked> 추천상품</label> <label class="check"><input type="checkbox"> 인기상품</label></strong></div>'
        '</div>'
        '<div class="hint">자동 진열로 설정된 메인분류는 체크 상태가 기본이며, 체크 해제 시 해당 분류의 진열 예외 상품으로 저장됩니다.</div>'
        '</td></tr>'
        '<tr><th>인기상품 포함 상태</th><td>'
        '<div class="tab-note"><div class="field"><label>수집 범위</label><strong>전체 상품 기준 / 예외 개별 상품 가능</strong><em>노출형태 관리의 인기상품 노출 관리와 연동됩니다.</em></div><div class="field"><label>현재 설정</label><strong><label class="radio"><input type="radio" checked> 포함</label> <label class="radio"><input type="radio"> 제외</label></strong><em>체크 해제 시 인기상품 수집 예외 상품으로 저장됩니다.</em></div></div>'
        '</td></tr>'
        '</table>'
    )
    header = card("상품 운영 헤더", '<div class="toolbar"><div class="toolbar-left"><span class="tag">상품코드 P-240318-118</span><span class="tag">판매중</span><span class="tag">PC 노출</span><span class="tag">모바일 노출</span></div><div class="toolbar-right"><a class="small-btn" href="#">미리보기</a><a class="small-btn" href="#">복사</a><a class="small-btn primary" href="#">저장</a></div></div>', "s12")
    tab_card = f'<section class="card s12 tab-card">{render_product_tabs(page)}<div class="tab-panel">{settings_table}<div class="sticky-save"><div class="save-box"><span class="muted">저장 전 카테고리/노출 영향 범위를 확인하세요.</span><a class="small-btn dark" href="#">저장</a></div></div></div></section>'
    return "".join([header, tab_card])


def render_generic_detail_tabs(page: dict[str, str]) -> str:
    labels = ["기본정보", "연결데이터", "운영메모", "변경이력"]
    tabs = "".join([f'<a class="{"active" if idx == 0 else ""}" href="#">{label}</a>' for idx, label in enumerate(labels)])
    return f'<section class="card s12 tab-card"><div class="tabs-nav">{tabs}</div><div class="tab-panel"><p>상세 페이지는 탭 단위로 정보를 분리하고, 수정 가능한 설정과 읽기 전용 이력을 분리해 보여줍니다.</p></div></section>'


def render_section_table(rows: list[tuple[str, str]]) -> str:
    html_rows = "".join([f"<tr><th>{label}</th><td>{value}</td></tr>" for label, value in rows])
    return f'<table class="section-table">{html_rows}</table>'


def wrap_product_tab(page: dict[str, str], inner: str) -> str:
    save = (
        '<div class="sticky-save"><div class="save-box">'
        '<span class="muted">저장 전 변경 영향 범위와 필수 검증 상태를 확인하세요.</span>'
        '<a class="small-btn" href="#">임시저장</a>'
        '<a class="small-btn dark" href="#">저장</a>'
        '</div></div>'
    )
    return f'<section class="card s12 tab-card">{render_product_tabs(page)}<div class="tab-panel">{inner}{save}</div></section>'


def render_product_workspace_tab(page: dict[str, str]) -> str:
    sections: dict[str, str] = {
        "product-basic-info": "".join([
            render_section_table([
                ("상품 기본 식별", '<div class="split2"><div class="field"><label>상품명</label><strong>테팔 듀얼존 에어프라이어 9L 블랙</strong><em>상품 카드, 상세 상단, 검색 결과에 공통 노출</em></div><div class="field"><label>상품코드</label><strong>P-240318-118</strong><em>외부 연동/운영 검색 기준값</em></div><div class="field"><label>품목 연결</label><strong>듀얼존 에어프라이어</strong><em>품목 공통 정보 상속 중</em></div><div class="field"><label>브랜드</label><strong>테팔</strong><em>브랜드전과 필터에 연결</em></div></div>'),
                ("분류/기본 정책", '<div class="split2"><div class="field"><label>대표 카테고리</label><strong>주방가전 > 에어프라이어</strong><em>대표 카테고리 기준 breadcrumb 생성</em></div><div class="field"><label>과세 구분</label><strong>과세</strong><em>세금 계산서/정산 로직과 연동</em></div><div class="field"><label>판매 단위</label><strong>1개</strong><em>기본 주문 단위</em></div><div class="field"><label>구매 가능 회원</label><strong>전체 회원</strong><em>성인 인증 미사용</em></div></div>'),
                ("검색/운영 메타", '<div class="split2"><div class="field"><label>검색 키워드</label><strong>에어프라이어, 듀얼존, 9L, 대용량</strong><em>통합 검색 가중치 적용</em></div><div class="field"><label>검색어 확장</label><strong>오븐형, 바스켓형, 저소음</strong><em>동의어/유사어 매핑</em></div><div class="field"><label>내부 관리 태그</label><strong>2026-봄신상 / 상세개선대상</strong><em>운영 필터용 비노출 태그</em></div><div class="field"><label>운영 메모</label><strong>5월 기획전 메인 진입 예정</strong><em>콘텐츠팀과 공용 메모</em></div></div>'),
            ]),
        ]),
        "product-specs": "".join([
            render_section_table([
                ("기본 스펙", '<div class="split2"><div class="field"><label>모델명</label><strong>QF-900</strong><em>모델 검색/CS 식별용</em></div><div class="field"><label>품명</label><strong>에어프라이어</strong><em>필수 표시정보 반영</em></div><div class="field"><label>용량</label><strong>9L</strong><em>옵션 정보와 동기화</em></div><div class="field"><label>소비전력</label><strong>1700W</strong><em>전기용품 필수 표기</em></div></div>'),
                ("규격/재질", '<div class="split2"><div class="field"><label>크기</label><strong>415 x 360 x 325 mm</strong><em>패키지 규격과 별도 관리</em></div><div class="field"><label>무게</label><strong>7.6kg</strong><em>배송 정책과 연동</em></div><div class="field"><label>재질</label><strong>스테인리스, ABS</strong><em>상세정보 재질표 자동 반영</em></div><div class="field"><label>구성품</label><strong>본체, 바스켓, 트레이, 설명서</strong><em>누락 시 검수 경고</em></div></div>'),
                ("필수 인증/고시", '<div class="split2"><div class="field"><label>KC 인증</label><strong>HU071234-26001</strong><em>전기용품 인증번호</em></div><div class="field"><label>정격전압</label><strong>220V / 60Hz</strong><em>전자상거래 고시 항목</em></div><div class="field"><label>제조국</label><strong>중국</strong><em>원산지 표기와 연동</em></div><div class="field"><label>품질보증기준</label><strong>구매일로부터 1년</strong><em>이용안내 탭과 동기화</em></div></div>'),
            ]),
        ]),
        "product-sales-info": "".join([
            render_section_table([
                ("가격 정책", '<div class="split2"><div class="field"><label>정상가</label><strong>219,000원</strong><em>기준가 / 세일율 계산 기준</em></div><div class="field"><label>판매가</label><strong>189,000원</strong><em>현재 노출 판매가</em></div><div class="field"><label>원가</label><strong>121,000원</strong><em>마진율 계산용 내부값</em></div><div class="field"><label>즉시 할인 반영가</label><strong>184,000원</strong><em>회원 할인 제외 기준</em></div></div>'),
                ("판매 운영", '<div class="split2"><div class="field"><label>판매 상태</label><strong>판매중</strong><em>PC/모바일 동시 판매</em></div><div class="field"><label>판매 기간</label><strong>상시 판매</strong><em>별도 종료일 없음</em></div><div class="field"><label>구매 수량 제한</label><strong>회원 1인 최대 3개</strong><em>비회원 구매 허용</em></div><div class="field"><label>장바구니 허용</label><strong>허용</strong><em>예약판매 상품 아님</em></div></div>'),
                ("정산/배송 연계", '<div class="split2"><div class="field"><label>출고 리드타임</label><strong>결제 후 1영업일</strong><em>평균 출고 기준</em></div><div class="field"><label>배송 타입</label><strong>일반배송</strong><em>냉장/설치 상품 아님</em></div><div class="field"><label>묶음배송 그룹</label><strong>주방가전 일반</strong><em>배송비 정책 코드 DL-11</em></div><div class="field"><label>해외배송</label><strong>미사용</strong><em>국내 전용 상품</em></div></div>'),
            ]),
        ]),
        "product-benefits": "".join([
            render_section_table([
                ("할인 정책", '<div class="split2"><div class="field"><label>즉시 할인</label><strong>5,000원</strong><em>상품 상세/목록 동시 노출</em></div><div class="field"><label>회원등급 할인</label><strong>VIP 3% / GOLD 2%</strong><em>쿠폰과 중복 가능</em></div><div class="field"><label>쿠폰 사용</label><strong>가능</strong><em>브랜드 쿠폰 제외 없음</em></div><div class="field"><label>적립금 사용</label><strong>가능</strong><em>최대 결제금액의 10%</em></div></div>'),
                ("혜택 노출", '<div class="split2"><div class="field"><label>혜택 문구</label><strong>즉시할인 + 등급할인 중복 가능</strong><em>상품 카드 하단 노출</em></div><div class="field"><label>사은품</label><strong>실리콘 집게 1개</strong><em>재고 소진 시 자동 종료</em></div><div class="field"><label>행사 배지</label><strong>5월 특가</strong><em>아이콘 탭과 연동</em></div><div class="field"><label>혜택 종료일</label><strong>2026-05-07 23:59</strong><em>종료 후 문구 자동 제거</em></div></div>'),
            ]),
        ]),
        "product-options-inventory": "".join([
            render_section_table([
                ("옵션 정책", '<div class="split2"><div class="field"><label>옵션 사용 방식</label><strong>조합형</strong><em>색상 x 용량 2축</em></div><div class="field"><label>옵션명 노출순서</label><strong>색상 > 용량</strong><em>프론트 동일 적용</em></div><div class="field"><label>재고 차감 기준</label><strong>옵션 단위</strong><em>상품 총재고 미사용</em></div><div class="field"><label>품절 정책</label><strong>재고 0 시 자동 품절</strong><em>재입고 알림 받기 노출</em></div></div>'),
                ("옵션 조합", '<table class="mini-table"><thead><tr><th>옵션 조합</th><th>추가금</th><th>판매가</th><th>옵션 SKU</th><th>재고</th><th>안전재고</th><th>상태</th></tr></thead><tbody><tr><td>블랙 / 9L</td><td>+0원</td><td>189,000원</td><td>QF9-BK-9L</td><td>428</td><td>60</td><td>판매중</td></tr><tr><td>크림 / 7L</td><td>-20,000원</td><td>169,000원</td><td>QF9-CR-7L</td><td>73</td><td>20</td><td>판매중</td></tr><tr><td>실버 / 12L</td><td>+40,000원</td><td>229,000원</td><td>QF9-SV-12L</td><td>0</td><td>20</td><td>판매중지</td></tr></tbody></table>'),
                ("재입고/품절 알림", '<div class="split2"><div class="field"><label>재입고 알림 신청</label><strong>사용</strong><em>품절 옵션에만 노출</em></div><div class="field"><label>알림 발송 기준</label><strong>재고 5개 이상</strong><em>옵션별 개별 발송</em></div><div class="field"><label>최근 신청 수</label><strong>실버 / 12L : 43건</strong><em>우선 발주 대상</em></div><div class="field"><label>안전재고 경고</label><strong>20개 이하 시 노란 경고</strong><em>목록 페이지와 연동</em></div></div>'),
            ]),
        ]),
        "product-images": "".join([
            render_section_table([
                ("대표/목록 이미지", '<table class="mini-table"><thead><tr><th>구분</th><th>파일명</th><th>권장 규격</th><th>현재 상태</th><th>ALT</th></tr></thead><tbody><tr><td>대표 이미지</td><td>qf9_main_black.jpg</td><td>1200x1200</td><td>적합 / 312KB</td><td>테팔 듀얼존 에어프라이어 9L 블랙</td></tr><tr><td>목록 썸네일</td><td>qf9_thumb_black.jpg</td><td>600x600</td><td>적합 / 118KB</td><td>듀얼존 에어프라이어 블랙 정면</td></tr><tr><td>모바일 대표</td><td>qf9_mobile_main.jpg</td><td>900x1200</td><td>적합 / 204KB</td><td>모바일용 대표 이미지</td></tr></tbody></table>'),
                ("상세용 이미지 세트", '<div class="split2"><div class="field"><label>상단 비주얼</label><strong>1장 등록</strong><em>상세 상단 메인 배너</em></div><div class="field"><label>USP 카드</label><strong>3장 등록</strong><em>핵심 장점 블록</em></div><div class="field"><label>설명 이미지</label><strong>8장 등록</strong><em>용량/구조/세척방법 설명</em></div><div class="field"><label>검수 상태</label><strong>비율/용량 적합</strong><em>누락 이미지 없음</em></div></div>'),
            ]),
        ]),
        "product-description": "".join([
            render_section_table([
                ("상세 콘텐츠 구성", '<table class="mini-table"><thead><tr><th>섹션</th><th>콘텐츠 유형</th><th>상태</th><th>노출 순서</th></tr></thead><tbody><tr><td>상단 USP</td><td>텍스트 + 아이콘</td><td>완료</td><td>1</td></tr><tr><td>제품 핵심 기능</td><td>배너 이미지</td><td>완료</td><td>2</td></tr><tr><td>듀얼존 비교</td><td>비교표</td><td>완료</td><td>3</td></tr><tr><td>세척/관리 안내</td><td>텍스트 + 이미지</td><td>완료</td><td>4</td></tr><tr><td>모바일 전용 요약</td><td>짧은 배너</td><td>검토중</td><td>5</td></tr></tbody></table>'),
                ("에디터/템플릿", '<div class="split2"><div class="field"><label>상세 템플릿</label><strong>프리미엄 가전형 v2</strong><em>공통 템플릿 일부 override</em></div><div class="field"><label>모바일 상세 분리</label><strong>사용</strong><em>모바일용 접힘 섹션 2개 포함</em></div><div class="field"><label>영상 삽입</label><strong>YouTube 1건</strong><em>자동재생 미사용</em></div><div class="field"><label>앵커 메뉴</label><strong>기능 / 스펙 / 후기 / 안내</strong><em>상세 상단 고정 메뉴</em></div></div>'),
            ]),
        ]),
        "product-related": "".join([
            render_section_table([
                ("연관/추천 상품", '<table class="mini-table"><thead><tr><th>유형</th><th>상품명</th><th>노출 위치</th><th>정렬</th><th>상태</th></tr></thead><tbody><tr><td>연관상품</td><td>테팔 실리콘 조리도구 세트</td><td>상세 하단</td><td>1</td><td>노출중</td></tr><tr><td>추천상품</td><td>테팔 에어프라이어 전용 종이호일</td><td>장바구니 추천</td><td>2</td><td>노출중</td></tr><tr><td>세트 제안</td><td>테팔 주방가전 스타터 패키지</td><td>상세 중단</td><td>3</td><td>예약노출</td></tr></tbody></table>'),
                ("교차판매 규칙", '<div class="split2"><div class="field"><label>자동 추천 룰</label><strong>동일 카테고리 + 리뷰 평점 4.5 이상</strong><em>수동 상품 우선 노출</em></div><div class="field"><label>제외 상품</label><strong>품절 / 판매종료 / 경쟁 브랜드</strong><em>자동 추천에서 제외</em></div><div class="field"><label>최대 노출 수</label><strong>4개</strong><em>모바일은 2개만 노출</em></div><div class="field"><label>성과 지표</label><strong>상세 전환율 4.2%</strong><em>최근 14일 기준</em></div></div>'),
            ]),
        ]),
        "product-visibility": "".join([
            render_section_table([
                ("아이콘/배지 설정", '<div class="split2"><div class="field"><label>기본 아이콘</label><strong>NEW / 무료배송</strong><em>상품 카드 공통 노출</em></div><div class="field"><label>프로모션 배지</label><strong>5월 특가</strong><em>혜택 종료일과 연동</em></div><div class="field"><label>채널별 노출</label><strong>PC 전체 / 모바일 전체</strong><em>검색결과, 카테고리, 추천영역 포함</em></div><div class="field"><label>노출 기간</label><strong>2026-04-20 ~ 2026-05-07</strong><em>만료 시 자동 제거</em></div></div>'),
                ("문구/뱃지 검수", '<div class="split2"><div class="field"><label>상품카드 혜택문구</label><strong>즉시할인 + 쿠폰 가능</strong><em>최대 18자 권장</em></div><div class="field"><label>상세 상단 배지</label><strong>대용량 / 저소음</strong><em>2개까지만 권장</em></div><div class="field"><label>자동 배지 규칙</label><strong>리뷰 100건 이상 시 BEST 후보</strong><em>수동 해제 가능</em></div><div class="field"><label>검수 상태</label><strong>문구 길이 적합</strong><em>과장 표현 금칙어 없음</em></div></div>'),
            ]),
        ]),
        "product-guide": "".join([
            render_section_table([
                ("배송/교환/반품 안내", '<div class="split2"><div class="field"><label>기본 배송 안내</label><strong>평일 14시 이전 결제 시 당일 출고</strong><em>도서산간 추가배송비 별도</em></div><div class="field"><label>교환/반품 기간</label><strong>수령 후 7일 이내</strong><em>단순 변심 왕복 배송비 고객 부담</em></div><div class="field"><label>회수 택배사</label><strong>CJ대한통운</strong><em>반품 자동 회수 가능</em></div><div class="field"><label>반품 불가 사유</label><strong>사용 흔적, 구성품 누락, 패키지 훼손</strong><em>전자제품 정책 적용</em></div></div>'),
                ("사용/AS 안내", '<div class="split2"><div class="field"><label>세척 방법</label><strong>바스켓 분리 후 중성세제 세척</strong><em>식기세척기 사용 가능 여부는 구성품별 상이</em></div><div class="field"><label>주의 사항</label><strong>예열 후 사용 / 공회전 10분 권장</strong><em>초기 냄새 제거 안내 포함</em></div><div class="field"><label>AS 정책</label><strong>공식 서비스센터 1년 무상</strong><em>소모품 제외</em></div><div class="field"><label>문의 채널</label><strong>브랜드 고객센터 / 상품 Q&A</strong><em>야간 자동응답 미사용</em></div></div>'),
            ]),
        ]),
        "product-seo": "".join([
            render_section_table([
                ("검색 최적화", '<div class="split2"><div class="field"><label>SEO URL</label><strong>/products/tefal-dualzone-airfryer-9l-black</strong><em>한글 슬러그 미사용</em></div><div class="field"><label>메타 타이틀</label><strong>테팔 듀얼존 에어프라이어 9L 블랙 | 대용량 에어프라이어</strong><em>권장 55자 이내</em></div><div class="field"><label>메타 설명</label><strong>듀얼존 조리, 9L 대용량, 간편 세척이 가능한 테팔 에어프라이어</strong><em>권장 110자 이내</em></div><div class="field"><label>대표 키워드</label><strong>에어프라이어, 듀얼존, 대용량, 테팔</strong><em>검색광고 키워드와 별도</em></div></div>'),
                ("검색/공유 미리보기", '<div class="split2"><div class="field"><label>OG 타이틀</label><strong>테팔 듀얼존 에어프라이어 9L 블랙</strong><em>카카오/페이스북 공유용</em></div><div class="field"><label>OG 이미지</label><strong>qf9_og_black.jpg</strong><em>1200x630 / 182KB</em></div><div class="field"><label>Canonical</label><strong>https://mall.example.com/products/tefal-dualzone-airfryer-9l-black</strong><em>중복 URL 정규화</em></div><div class="field"><label>구조화 데이터</label><strong>Product / Offer / AggregateRating 사용</strong><em>리뷰 186건 연동</em></div></div>'),
            ]),
        ]),
    }
    content = sections.get(page["slug"], render_modules(page))
    return wrap_product_tab(page, content)


def render_fruit_product_list_admin(page: dict[str, str]) -> str:
    detail_link = href(page, "product-detail")
    search_rows = [
        ("검색어", '<select class="select"><option>상품명</option><option>상품코드</option><option>품종</option></select><input class="input" value="설향 딸기">'),
        ("기간검색", '<select class="select"><option>등록일</option><option>수정일</option><option>출고 시작일</option></select><input class="datebox" value="2026-04-01"><span>~</span><input class="datebox" value="2026-04-20"><a class="small-btn" href="#">오늘</a><a class="small-btn" href="#">7일</a><a class="small-btn" href="#">1개월</a><a class="small-btn dark" href="#">전체</a>'),
        ("카테고리", '<select class="select"><option>1차 카테고리</option><option selected>과일</option></select><select class="select"><option>2차 카테고리</option><option selected>딸기</option></select><label class="check"><input type="checkbox" checked> 품절 제외</label>'),
        ("산지/배송", '<select class="select"><option>산지 전체</option><option selected>논산</option><option>제주</option><option>청송</option></select><label class="check"><input type="checkbox" checked> 새벽배송 가능</label><label class="check"><input type="checkbox" checked> 무료배송 표기</label>'),
        ("판매상태", '<label class="radio"><input type="radio" checked> 판매중</label><label class="radio"><input type="radio"> 품절</label><label class="radio"><input type="radio"> 일시중지</label><span class="muted">|</span><label class="check"><input type="checkbox" checked> 오늘출발</label><label class="check"><input type="checkbox"> 선물세트</label>'),
    ]
    search_html = "".join(
        [f'<div class="search-row"><div class="search-label">{label}</div><div class="search-value">{inner}</div></div>' for label, inner in search_rows]
    )
    summary = '<span class="muted">검색 <span class="count-strong">38건</span> / 전체 <span class="count-strong">412건</span> / 판매중 351건 / 품절 18건 / 오늘출발 143건 / 새벽배송 96건 / 리뷰 100건 이상 24건</span>'
    bulk = (
        '<div class="bulk-actions">'
        '<a class="small-btn dark" href="#">판매/노출 수정</a>'
        '<a class="small-btn dark" href="#">상태 라벨 수정</a>'
        '<a class="small-btn" href="#">가격/할인 수정</a>'
        '<a class="small-btn" href="#">배송정책 변경</a>'
        '<a class="small-btn" href="#">품절 처리</a>'
        '<a class="small-btn" href="#">선택 복사</a>'
        '<a class="small-btn" href="#">선택 삭제</a>'
        '</div>'
    )
    rows = [
        ("38", "FR-ST-001", "대표", "프리미엄 설향 딸기 1kg", "논산 / 설향 / 15~18입 / 11브릭스+", "30,900원", "23% / 100g당 3,090원", "오늘출발 · 새벽배송 · 무료배송", "판매중 · 노출", "124", "247 / 7", "2026-04-20<br>2026-04-20"),
        ("37", "FR-MG-014", "대표", "제주 애플망고 선물세트 2kg", "서귀포 / 특대과 / 후숙상품", "47,900원", "14% / 100g당 2,395원", "예약출고 · 무료배송", "판매중 · 노출", "62", "89 / 13", "2026-04-19<br>2026-04-20"),
        ("36", "FR-CI-008", "대표", "성주 참외 혼합 3kg", "성주 / 로열과 / 8~10과", "24,500원", "정가 노출", "오늘출발 · 일반배송", "품절 · 노출", "0", "51 / 5", "2026-04-18<br>2026-04-19"),
    ]
    body_rows = []
    for no, code, thumb, name, meta, price, price_meta, shipping, status, stock, cs, dates in rows:
        body_rows.append(
            "<tr>"
            f'<td class="center"><input type="checkbox"></td>'
            f'<td class="center">{no}</td>'
            f'<td class="center">{code}</td>'
            f'<td class="center"><div class="thumb">{thumb}</div></td>'
            f'<td><div class="name-cell"><strong>{name}</strong><span>{meta}</span></div></td>'
            f'<td class="center"><div class="status-stack">{price}<br><span class="muted">{price_meta}</span></div></td>'
            f'<td class="center"><div class="status-stack">{shipping}</div></td>'
            f'<td class="center"><div class="status-stack">{status}</div></td>'
            f'<td class="center">{stock}</td>'
            f'<td class="center">{cs}</td>'
            f'<td class="center">{dates}</td>'
            f'<td class="center"><a class="small-btn" href="{detail_link}">상세</a></td>'
            "</tr>"
        )
    table = (
        '<table class="admin-table"><thead><tr>'
        '<th class="center" style="width:42px"><input type="checkbox"></th>'
        '<th class="center" style="width:60px">번호</th>'
        '<th class="center" style="width:110px">상품코드</th>'
        '<th class="center" style="width:70px">이미지</th>'
        '<th>상품정보</th>'
        '<th class="center" style="width:150px">판매가</th>'
        '<th class="center" style="width:150px">배송/혜택</th>'
        '<th class="center" style="width:120px">판매/노출</th>'
        '<th class="center" style="width:70px">재고</th>'
        '<th class="center" style="width:100px">리뷰/Q&A</th>'
        '<th class="center" style="width:120px">등록/수정일</th>'
        '<th class="center" style="width:80px">관리</th>'
        f'</tr></thead><tbody>{"".join(body_rows)}</tbody></table>'
    )
    return "".join([
        card("상품 검색", f'<div class="search-panel">{search_html}<div class="search-actions"><a class="btn primary" href="#">검색</a></div></div>', "s12"),
        f'<div class="toolbar s12"><div class="toolbar-left">{summary}</div><div class="toolbar-right"><select class="select"><option>등록일순</option><option>리뷰순</option><option>판매가순</option></select><select class="select"><option>10개 보기</option><option>30개 보기</option><option>50개 보기</option></select></div></div>',
        card("일괄 작업", bulk, "s12", "상품 카드와 상세 상단 노출 정책까지 함께 변경"),
        card("상품 리스트", table, "s12", "과일 상품의 산지, 당도, 배송 조건, CS 지표를 함께 관리"),
    ])


def render_fruit_product_detail_admin(page: dict[str, str]) -> str:
    category_picker = (
        '<div class="category-picker">'
        '<div class="pick-col"><strong>카테고리 선택</strong><div class="hint">과일 상품은 대표 카테고리와 기획전 카테고리를 함께 연결합니다.</div><div class="spacer-top"><a class="small-btn" href="#">카테고리 일괄선택</a></div></div>'
        '<div class="pick-col">과일<br>선물세트<br>제철과일<br>친환경</div>'
        '<div class="pick-col">딸기<br>망고<br>참외<br>사과</div>'
        '<div class="pick-col">설향 딸기<br>애플망고<br>혼합과일</div>'
        '<div class="pick-col">오늘출발<br>새벽배송<br>무료배송</div>'
        f'<div class="pick-action"><a class="btn primary" href="{href(page, "product-detail")}">선택</a></div>'
        '</div>'
    )
    selected_categories = (
        '<table class="mini-table"><thead><tr><th style="width:120px">대표설정</th><th>연결된 카테고리</th><th style="width:120px">카테고리 코드</th><th style="width:100px">연결해제</th></tr></thead>'
        '<tbody>'
        '<tr><td class="center"><label class="radio"><input type="radio" checked> 대표</label></td><td>과일 &gt; 딸기 &gt; 설향딸기</td><td class="center">FR-004</td><td class="center"><a class="small-btn" href="#">삭제</a></td></tr>'
        '<tr><td class="center"><label class="radio"><input type="radio"> 선택</label></td><td>기획전 &gt; 오늘출발 &gt; 신선추천</td><td class="center">EV-117</td><td class="center"><a class="small-btn" href="#">삭제</a></td></tr>'
        '</tbody></table>'
        '<div class="hint"><label class="check"><input type="checkbox" checked> 상품 카드 상단 고정 진열 적용</label> 메인 추천 영역과 제철 과일 큐레이션에 함께 사용합니다.</div>'
    )
    settings_table = (
        '<table class="section-table">'
        f'<tr><th>카테고리 연결</th><td>{category_picker}<div class="divider"></div>{selected_categories}</td></tr>'
        '<tr><th>판매/노출 상태</th><td>'
        '<div class="split2">'
        '<div class="field"><label>웹 노출 상태</label><strong><label class="radio"><input type="radio" checked> 노출함</label> <label class="radio"><input type="radio"> 숨김</label></strong><em>상품 카드, 검색 결과, 기획전 영역에 동일 적용</em></div>'
        '<div class="field"><label>판매 상태</label><strong><label class="radio"><input type="radio" checked> 판매중</label> <label class="radio"><input type="radio"> 품절</label> <label class="radio"><input type="radio"> 판매안함</label></strong><em>품절 시 하단 구매 버튼은 품절 텍스트로 전환</em></div>'
        '<div class="field"><label>상태 라벨</label><strong><label class="check"><input type="checkbox" checked> 오늘출발</label> <label class="check"><input type="checkbox" checked> 새벽배송</label> <label class="check"><input type="checkbox" checked> 무료배송</label></strong><em>제품카드 상단과 배송 정보 영역에 노출</em></div>'
        '<div class="field"><label>품절 표현</label><strong>DIM 처리 + SOLD OUT 텍스트</strong><em>카드 이미지, 구매 버튼, 장바구니 버튼을 함께 제어</em></div>'
        '</div>'
        '</td></tr>'
        '<tr><th>상품 카드 노출</th><td>'
        '<div class="split2">'
        '<div class="field"><label>카드 핵심 정보</label><strong>상품명 / 할인율 / 판매가 / 정가 / 리뷰 / 배송배지</strong><em>제품카드.svg 기준 구성</em></div>'
        '<div class="field"><label>카드 배지</label><strong>NEW / 친환경 / 제철 / 기부과일</strong><em>상품 속성에 따라 조합 노출</em></div>'
        '<div class="field"><label>기부과일 문구</label><strong>아이들에게 딸기 2알이 전달돼요</strong><em>혜택 영역 하단 문구로 노출</em></div>'
        '<div class="field"><label>장바구니 중복 처리</label><strong>동일 상품 존재 시 확인 팝업 노출</strong><em>제품상세의 담기 액션과 동일 정책 사용</em></div>'
        '</div>'
        '</td></tr>'
        '<tr><th>상세 상단/구매영역</th><td>'
        '<div class="split2">'
        '<div class="field"><label>상세 상단 노출</label><strong>대표 이미지 / 평점 / 리뷰수 / 구매수 / 100g당 가격 / 쿠폰 / 배송정보</strong><em>상품정보.svg의 2~7번 영역 기준</em></div>'
        '<div class="field"><label>하단 구매영역</label><strong>찜 / 장바구니 / 바로구매 sticky</strong><em>단일상품은 바로구매, 옵션상품은 구매하기로 노출</em></div>'
        '<div class="field"><label>리뷰/Q&A 진입</label><strong>리뷰 만족도 영역, Q&A 전체보기 버튼 사용</strong><em>리뷰와 문의가 없으면 각 영역은 숨김 처리 가능</em></div>'
        '<div class="field"><label>탭 노출</label><strong>상세설명 / 리뷰 / 상품정보 / Q&A / 보관/손질</strong><em>상세정보.svg 기준 탭 구성을 사용</em></div>'
        '</div>'
        '</td></tr>'
        '</table>'
    )
    header = card(
        "상품 운영 헤더",
        '<div class="toolbar"><div class="toolbar-left"><span class="tag">상품코드 FR-ST-001</span><span class="tag">판매중</span><span class="tag">오늘출발</span><span class="tag">새벽배송</span><span class="tag">무료배송</span></div><div class="toolbar-right"><a class="small-btn" href="#">미리보기</a><a class="small-btn" href="#">복사</a><a class="small-btn primary" href="#">저장</a></div></div>',
        "s12",
    )
    tab_card = f'<section class="card s12 tab-card">{render_product_tabs(page)}<div class="tab-panel">{settings_table}<div class="sticky-save"><div class="save-box"><span class="muted">노출, 판매, 품절 표현이 카드와 상세 전체에 함께 반영됩니다.</span><a class="small-btn dark" href="#">저장</a></div></div></div></section>'
    return "".join([header, tab_card])


def render_fruit_product_workspace_tab(page: dict[str, str]) -> str:
    sections: dict[str, str] = {
        "product-basic-info": "".join([
            render_section_table([
                ("상품 기본 식별", '<div class="split2"><div class="field"><label>상품명</label><strong>프리미엄 설향 딸기 1kg</strong><em>상품 카드, 상세 상단, 리뷰/Q&A 헤더에 공통 사용</em></div><div class="field"><label>상품코드</label><strong>FR-ST-001</strong><em>운영 검색, 외부 송장 연동, CS 조회 기준값</em></div><div class="field"><label>품목</label><strong>딸기</strong><em>품목별 카드/상세 기본 템플릿 연결</em></div><div class="field"><label>대표 카테고리</label><strong>과일 &gt; 딸기 &gt; 설향딸기</strong><em>breadcrumb, 추천 진열, 필터 기본값</em></div></div>'),
                ("상품 카드 문구", '<div class="split2"><div class="field"><label>보조 문구</label><strong>1인가구 8입분</strong><em>상품명 우측 요약 텍스트로 노출</em></div><div class="field"><label>만족도 문구</label><strong>고객들이 92% 만족했어요.</strong><em>리뷰 요약 영역 타이틀</em></div><div class="field"><label>검색 키워드</label><strong>설향, 딸기, 논산딸기, 새벽배송, 선물용</strong><em>검색 가중치와 추천 랭킹에 반영</em></div><div class="field"><label>운영 메모</label><strong>어린이 간식 기획전 메인 노출 상품</strong><em>MD/콘텐츠팀 공용 메모</em></div></div>'),
                ("배지/속성", '<div class="split2"><div class="field"><label>기본 배지</label><strong>오늘출발 / 새벽배송 / 무료배송</strong><em>상세 상단과 카드에 동시 노출</em></div><div class="field"><label>프로모션 배지</label><strong>NEW / 친환경 / 제철</strong><em>제품카드.svg의 태그 출력 기준</em></div><div class="field"><label>기부과일 연계</label><strong>사용</strong><em>구매 시 아이들에게 딸기 2알 전달 문구 노출</em></div><div class="field"><label>대표 상태 라벨</label><strong>단일상품</strong><em>옵션형으로 전환 시 구매영역 노출 규칙 변경</em></div></div>'),
            ]),
        ]),
        "product-specs": "".join([
            render_section_table([
                ("산지/규격 정보", '<div class="split2"><div class="field"><label>품종</label><strong>설향</strong><em>상품정보 탭과 검색 필터에 사용</em></div><div class="field"><label>산지</label><strong>충남 논산</strong><em>원산지 표기와 산지 스토리 영역에 동시 반영</em></div><div class="field"><label>선별 규격</label><strong>특 / 15~18입 / 1kg</strong><em>상품명 하단 규격 설명과 연동</em></div><div class="field"><label>당도 기준</label><strong>11브릭스+</strong><em>검수 통과 기준, 상세 HTML에도 강조 노출</em></div></div>'),
                ("신선식품 기본정보", '<div class="split2"><div class="field"><label>수확/입고일</label><strong>수확 후 24시간 내 입고</strong><em>출고 캘린더 기준으로 매일 갱신</em></div><div class="field"><label>보관 온도</label><strong>냉장 0~4도</strong><em>보관/손질 탭과 배송 안내에 공통 적용</em></div><div class="field"><label>소비 권장기간</label><strong>수령 후 2~3일 내 섭취</strong><em>신선도 안내 문구</em></div><div class="field"><label>손질 상태</label><strong>세척 전 원물 출고</strong><em>꼭지 제거/세척 여부 사전 안내</em></div></div>'),
                ("상품정보 탭 고시", '<div class="split2"><div class="field"><label>원산지</label><strong>국산</strong><em>상품정보 탭 필수 고시 항목</em></div><div class="field"><label>식품 유형</label><strong>농산물</strong><em>가공식품/건과일과 구분되는 기준값</em></div><div class="field"><label>포장재질</label><strong>PET 트레이 + 종이 슬리브</strong><em>상세 HTML의 패키지 소개와 동일하게 표기</em></div><div class="field"><label>주의사항</label><strong>세척 후 꼭지 제거, 장시간 상온 방치 금지</strong><em>보관/손질 탭과 FAQ 답변 템플릿에 사용</em></div></div>'),
            ]),
        ]),
        "product-sales-info": "".join([
            render_section_table([
                ("가격 정보", '<div class="split2"><div class="field"><label>정가</label><strong>39,900원</strong><em>할인 미적용 기준가</em></div><div class="field"><label>판매가</label><strong>30,900원</strong><em>상품정보.svg 가격 카드의 현재 판매가</em></div><div class="field"><label>할인율</label><strong>23%</strong><em>상품 카드와 상세 상단에 노출</em></div><div class="field"><label>100g당 가격</label><strong>3,090원</strong><em>중량형 과일 상품 공통 표기</em></div></div>'),
                ("배송 정책", '<div class="split2"><div class="field"><label>택배사</label><strong>CJ대한통운</strong><em>배송정보 영역 제목 아래 노출</em></div><div class="field"><label>출발 예정일</label><strong>모레 4/10(금) 출발 예정</strong><em>오늘출발 컷오프 이후에는 자동 갱신</em></div><div class="field"><label>배송 방식</label><strong>새벽배송 가능 / 일부 지역 제외</strong><em>지역 제한 문구까지 함께 관리</em></div><div class="field"><label>배송비</label><strong>2,500원 (50,000원 이상 무료배송)</strong><em>무료배송 케이스에서는 배송비 영역 문구 전환</em></div></div>'),
                ("구매/품절 정책", '<div class="split2"><div class="field"><label>최소/최대 구매수량</label><strong>1개 / 5개</strong><em>대량 구매로 인한 품질 편차 방지</em></div><div class="field"><label>장바구니 중복 확인</label><strong>사용</strong><em>동일 상품 존재 시 확인 팝업 노출</em></div><div class="field"><label>품절 버튼 문구</label><strong>품절</strong><em>sticky 구매영역, 옵션 바텀시트, 카드에 동일 적용</em></div><div class="field"><label>바로구매 정책</label><strong>단일상품은 바로구매, 옵션상품은 구매하기</strong><em>상품정보.svg 하단 구매영역 기준</em></div></div>'),
            ]),
        ]),
        "product-benefits": "".join([
            render_section_table([
                ("쿠폰/할인", '<div class="split2"><div class="field"><label>이벤트 쿠폰</label><strong>첫 구매 웰컴 쿠폰 3,000원</strong><em>상세 상단 가격 아래 카드형으로 노출</em></div><div class="field"><label>쿠폰 버튼 문구</label><strong>쿠폰받기</strong><em>미사용 쿠폰만 노출, 발급 후 버튼 숨김</em></div><div class="field"><label>등급 혜택</label><strong>VIP 5% / GOLD 3%</strong><em>추가 할인 정책, 상세 화면에는 문구만 노출</em></div><div class="field"><label>중복 가능 여부</label><strong>즉시 할인 + 쿠폰 중복 허용</strong><em>회원 할인은 별도 계산</em></div></div>'),
                ("기부/브랜드 혜택", '<div class="split2"><div class="field"><label>기부과일 문구</label><strong>아이들에게 딸기 2알이 전달돼요</strong><em>제품카드.svg의 구매 문구 관리 항목</em></div><div class="field"><label>브랜드 스토리 배너</label><strong>논산 파머스 협업 배너 노출</strong><em>상세 HTML 상단 USP 영역</em></div><div class="field"><label>행사 배지</label><strong>봄 제철 추천</strong><em>상품 카드 태그와 상세 상단 배지에 사용</em></div><div class="field"><label>혜택 종료일</label><strong>2026-05-07 23:59</strong><em>종료 시 문구와 배지 자동 제거</em></div></div>'),
            ]),
        ]),
        "product-options-inventory": "".join([
            render_section_table([
                ("옵션 구조", '<div class="split2"><div class="field"><label>판매 형태</label><strong>단일상품 + 추가옵션</strong><em>옵션 바텀시트는 선물포장/보냉백 추가용</em></div><div class="field"><label>필수옵션</label><strong>중량 선택: 500g / 1kg / 2kg</strong><em>옵션형 상세로 전환 시 구매 버튼 텍스트도 변경</em></div><div class="field"><label>추가옵션</label><strong>선물포장 / 보냉백 / 쇼핑백</strong><em>옵션 바텀시트의 추가상품 영역</em></div><div class="field"><label>수량 증감</label><strong>1단위 증감</strong><em>옵션 시트 하단 수량 스테퍼 사용</em></div></div>'),
                ("옵션 재고", '<table class="mini-table"><thead><tr><th>옵션</th><th>판매가</th><th>옵션 SKU</th><th>재고</th><th>안전재고</th><th>출고상태</th></tr></thead><tbody><tr><td>500g</td><td>17,900원</td><td>FR-ST-001-500</td><td>87</td><td>20</td><td>오늘출발</td></tr><tr><td>1kg</td><td>30,900원</td><td>FR-ST-001-1000</td><td>124</td><td>30</td><td>오늘출발</td></tr><tr><td>2kg</td><td>58,000원</td><td>FR-ST-001-2000</td><td>9</td><td>10</td><td>품절 임박</td></tr></tbody></table>'),
                ("품절/입고 알림", '<div class="split2"><div class="field"><label>입고 알림</label><strong>사용</strong><em>옵션별 품절 상태일 때만 노출</em></div><div class="field"><label>품절 임계치</label><strong>안전재고 10개 이하</strong><em>관리자 목록의 품절 임박 필터와 연동</em></div><div class="field"><label>옵션 시트 기본값</label><strong>대표 옵션 1kg 자동 선택</strong><em>단일상품일 때는 즉시 바로구매 버튼 노출</em></div><div class="field"><label>묶음/대체출고</label><strong>미사용</strong><em>과일 신선도 이슈로 대체 규칙은 수동 처리</em></div></div>'),
            ]),
        ]),
        "product-images": "".join([
            render_section_table([
                ("대표/썸네일 이미지", '<table class="mini-table"><thead><tr><th>구분</th><th>파일명</th><th>권장 규격</th><th>노출 위치</th><th>ALT</th></tr></thead><tbody><tr><td>대표 이미지</td><td>strawberry_main_01.jpg</td><td>1200x1200</td><td>상품 카드 / 상세 상단</td><td>프리미엄 설향 딸기 1kg 대표 이미지</td></tr><tr><td>상태 라벨형 썸네일</td><td>strawberry_main_badge.jpg</td><td>1200x1200</td><td>오늘출발 / 제철 배지 포함 카드</td><td>오늘출발 설향 딸기 카드 이미지</td></tr><tr><td>모바일 상세 상단</td><td>strawberry_mobile_cover.jpg</td><td>1080x1440</td><td>상품정보.svg 2번 영역</td><td>설향 딸기 상세 상단 이미지</td></tr></tbody></table>'),
                ("갤러리/상세 이미지", '<div class="split2"><div class="field"><label>갤러리 타입</label><strong>원물 / 패키지 / 박스컷 / 확대컷</strong><em>썸네일 전환 버튼으로 연결</em></div><div class="field"><label>공유 버튼</label><strong>사용</strong><em>상세 상단 이미지 우측 하단 공유 버튼 노출</em></div><div class="field"><label>상세 HTML 이미지</label><strong>산지소개 3장 / 패키지 2장 / 식품정보 1장</strong><em>상세설명 탭 콘텐츠와 동기화</em></div><div class="field"><label>검수 상태</label><strong>모든 이미지 색감/텍스트 안전영역 적합</strong><em>썸네일 잘림 없음</em></div></div>'),
            ]),
        ]),
        "product-description": "".join([
            render_section_table([
                ("상세 탭 구성", '<table class="mini-table"><thead><tr><th>탭</th><th>콘텐츠</th><th>상태</th><th>비고</th></tr></thead><tbody><tr><td>상세설명</td><td>산지 소개 / 선별 기준 / 패키지 / 식품 고시</td><td>사용</td><td>펼쳐보기 버튼 적용</td></tr><tr><td>리뷰</td><td>평점 요약 / 포토 리뷰 / 리뷰 전체보기</td><td>사용</td><td>리뷰 0건일 때 empty</td></tr><tr><td>상품정보</td><td>원산지 / 중량 / 배송 / 구매영역</td><td>사용</td><td>상세 상단 요약과 별도 유지</td></tr><tr><td>Q&A</td><td>카드형 요약 / 전체보기 / 문의하기</td><td>사용</td><td>비밀글 처리 포함</td></tr><tr><td>보관/손질</td><td>냉장 보관 / 세척 / 후숙 / 손질 팁</td><td>사용</td><td>후숙 상품일 때만 추가 문구</td></tr></tbody></table>'),
                ("상세 HTML 정책", '<div class="split2"><div class="field"><label>상세 설명 방식</label><strong>HTML 에디터 + 펼쳐보기 버튼</strong><em>상세정보.svg의 아코디언 패턴 사용</em></div><div class="field"><label>기본 섹션</label><strong>산지 소개 / 선별 기준 / 패키지 / 식품정보 / 교환안내</strong><em>섹션 순서는 고정, 문구는 수정 가능</em></div><div class="field"><label>모바일 전용 요약</label><strong>상단 1개 블록 사용</strong><em>배송/보관 핵심 정보만 재노출</em></div><div class="field"><label>콘텐츠 검수</label><strong>원산지/중량/배송비 상단 정보와 일치</strong><em>중복 표기 충돌 방지</em></div></div>'),
            ]),
        ]),
        "product-related": "".join([
            render_section_table([
                ("연관/추천 상품", '<table class="mini-table"><thead><tr><th>유형</th><th>상품명</th><th>노출 위치</th><th>정렬</th><th>상태</th></tr></thead><tbody><tr><td>함께 사면 좋은 상품</td><td>국산 블루베리 500g</td><td>상세 하단 추천</td><td>1</td><td>노출중</td></tr><tr><td>선물 제안</td><td>제주 애플망고 선물세트 2kg</td><td>상세 중단</td><td>2</td><td>노출중</td></tr><tr><td>제철 큐레이션</td><td>성주 참외 혼합 3kg</td><td>카테고리 추천영역</td><td>3</td><td>예약노출</td></tr></tbody></table>'),
                ("추천 규칙", '<div class="split2"><div class="field"><label>자동 추천 기준</label><strong>동일 카테고리 + 만족도 90% 이상</strong><em>리뷰 만족도 요약과 연동</em></div><div class="field"><label>제외 조건</label><strong>품절 / 판매중지 / 배송권역 상이</strong><em>새벽배송 상품끼리 우선 추천</em></div><div class="field"><label>최대 노출 수</label><strong>4개</strong><em>모바일은 2개씩 슬라이드</em></div><div class="field"><label>성과 메모</label><strong>상세 하단 전환율 3.8%</strong><em>최근 14일 기준</em></div></div>'),
            ]),
        ]),
        "product-visibility": "".join([
            render_section_table([
                ("상품 카드 노출 제어", '<div class="split2"><div class="field"><label>카드 정보</label><strong>상품명 / 할인율 / 판매가 / 정가 / 평점 / 리뷰수 / 배송배지</strong><em>제품카드.svg 1~4번 항목 기준</em></div><div class="field"><label>카드 태그</label><strong>NEW / 친환경 / 제철 / 오늘출발</strong><em>최대 3개 노출 권장</em></div><div class="field"><label>품절 표현</label><strong>DIM + SOLD OUT</strong><em>재고 0, 타임세일 종료 시 동일 사용</em></div><div class="field"><label>기부과일 텍스트</label><strong>노출</strong><em>혜택 항목 활성화 시 가격 하단에 표시</em></div></div>'),
                ("상세 상단 노출 제어", '<div class="split2"><div class="field"><label>요약 정보</label><strong>평점 / 리뷰수 / 구매수 / 1인가구 8입분</strong><em>상품정보.svg 3번 영역</em></div><div class="field"><label>가격 카드</label><strong>할인율 / 판매가 / 정가 / 100g당 가격 / 배송비</strong><em>무료배송일 때 문구 전환</em></div><div class="field"><label>쿠폰 영역</label><strong>활성</strong><em>발급 가능한 쿠폰이 없으면 영역 숨김</em></div><div class="field"><label>리뷰 만족도 영역</label><strong>활성</strong><em>리뷰가 없으면 빈 영역 대신 숨김 처리</em></div></div>'),
                ("구매영역 상태", '<div class="split2"><div class="field"><label>sticky 하단 액션</label><strong>찜 / 장바구니 / 바로구매</strong><em>단일상품 기준, 옵션형은 구매하기로 변경</em></div><div class="field"><label>장바구니 확인 팝업</label><strong>사용</strong><em>동일 상품 존재 시 "장바구니에 같은 상품이 있어요" 팝업 노출</em></div><div class="field"><label>품절 상태 액션</label><strong>찜 / 장바구니 / 품절</strong><em>상품정보.svg 5-1 영역 기준</em></div><div class="field"><label>탭 숨김 정책</label><strong>리뷰/Q&A/보관 탭별 데이터 없을 때 숨김 허용</strong><em>운영에서 강제 노출 가능</em></div></div>'),
            ]),
        ]),
        "product-guide": "".join([
            render_section_table([
                ("보관/손질 안내", '<div class="split2"><div class="field"><label>보관 방법</label><strong>수령 즉시 냉장 보관, 키친타월을 깐 밀폐용기 권장</strong><em>보관/손질 탭 기본 문구</em></div><div class="field"><label>손질 방법</label><strong>꼭지는 먹기 직전에 제거, 흐르는 물에 빠르게 세척</strong><em>과육 손상 방지 안내</em></div><div class="field"><label>후숙 여부</label><strong>후숙 불필요</strong><em>망고/키위 등 후숙 상품은 별도 문구 사용</em></div><div class="field"><label>신선도 이슈 대응</label><strong>무름/파손 사진 접수 시 CS 검토 후 재발송 또는 환불</strong><em>CS 답변 템플릿과 동일 기준</em></div></div>'),
                ("배송/교환/반품", '<div class="split2"><div class="field"><label>배송 안내</label><strong>새벽배송 가능 / 일부 지역 제외</strong><em>상세 상단 배송 정보와 동일</em></div><div class="field"><label>교환/반품 불가</label><strong>단순 변심, 수령 후 장시간 방치, 일부 섭취 후 접수</strong><em>신선식품 기준 적용</em></div><div class="field"><label>예외 보상 기준</label><strong>파손, 오배송, 부패는 사진 확인 후 즉시 처리</strong><em>수령 당일 접수 원칙</em></div><div class="field"><label>문의 템플릿</label><strong>당도/산지/보관/출고일/선물포장</strong><em>Q&A 답변 초안 자동 추천용</em></div></div>'),
            ]),
        ]),
        "product-seo": "".join([
            render_section_table([
                ("검색 최적화", '<div class="split2"><div class="field"><label>SEO URL</label><strong>/products/premium-seolhyang-strawberry-1kg</strong><em>영문 슬러그 고정</em></div><div class="field"><label>메타 타이틀</label><strong>프리미엄 설향 딸기 1kg | 논산 산지직송 새벽배송</strong><em>권장 55자 이내</em></div><div class="field"><label>메타 설명</label><strong>논산 산지에서 선별한 설향 딸기 1kg, 오늘출발과 새벽배송으로 신선하게 받아보세요.</strong><em>권장 110자 이내</em></div><div class="field"><label>대표 키워드</label><strong>설향딸기, 논산딸기, 새벽배송딸기, 딸기선물</strong><em>검색광고 키워드와는 별도 관리</em></div></div>'),
                ("공유/구조화 데이터", '<div class="split2"><div class="field"><label>OG 타이틀</label><strong>프리미엄 설향 딸기 1kg</strong><em>공유용 제목</em></div><div class="field"><label>OG 이미지</label><strong>strawberry_og_1200x630.jpg</strong><em>1200x630</em></div><div class="field"><label>Canonical</label><strong>https://fruit.example.com/products/premium-seolhyang-strawberry-1kg</strong><em>중복 URL 정규화</em></div><div class="field"><label>구조화 데이터</label><strong>Product / Offer / AggregateRating / FAQ</strong><em>리뷰와 FAQ(Q&A) 요약까지 사용</em></div></div>'),
            ]),
        ]),
    }
    content = sections.get(page["slug"], render_modules(page))
    return wrap_product_tab(page, content)


def render_dashboard(page: dict[str, str]) -> str:
    alerts = [("상품 정보 누락", "상세정보 미완성 상품 11건", "상품 상세로 이동"), ("Q&A SLA 초과", "24시간 초과 문의 3건", "답변 대기 관리"), ("리뷰 신고", "광고성/욕설 신고 6건", "신고 리뷰 처리"), ("전시 예약", "오늘 시작 예정 전시 2건", "전시 그룹 상세")]
    items = "".join([f'<div class="module"><label>{escape(a)}</label><strong>{escape(b)}</strong><em>{escape(c)}</em></div>' for a, b, c in alerts])
    sections = [
        ("상품 운영 집중", "판매중 943 / 예약 22 / 숨김 57", "상세/이미지/가격 점검"),
        ("리뷰 운영 집중", "답변 미작성 214 / 신고 6", "저평점 리뷰 우선 대응"),
        ("Q&A 운영 집중", "대기 14 / 마스킹 필요 5", "24시간 SLA 관리"),
    ]
    summary = "".join([f'<div class="field"><label>{escape(a)}</label><strong>{escape(b)}</strong><em>{escape(c)}</em></div>' for a, b, c in sections])
    return "".join([
        card("우선 처리 이슈", f'<div class="stack">{items}</div>', "s8", "오늘 바로 처리할 건"),
        card("운영 포커스", f'<div class="split3">{summary}</div>', "s4", "섹션별 집중 과제"),
        render_activity(page),
        render_checklist(page),
        render_table(PAGE_BY_SLUG["product-list"], "금일 주시 상품", "상품 운영에서 바로 볼 목록"),
        render_table(PAGE_BY_SLUG["qna-pending-queue"], "답변 대기 큐", "운영 대시보드에서 확인하는 실시간 큐"),
    ])


def render_category_tree_admin(page: dict[str, str]) -> str:
    merchandising_href = href(page, "merchandising")
    display_href = href(page, "category-display-settings")
    templates_href = href(page, "category-attribute-templates")
    product_list_href = href(page, "product-list")
    tree = """
      <ul>
        <li><span class="tree-node open">과일 <span class="tree-code">001</span></span>
          <ul>
            <li><span class="tree-node open">제철과일 <span class="tree-code">001001</span></span>
              <ul>
                <li><span class="tree-node leaf active">딸기 <span class="tree-code">001001001</span></span></li>
                <li><span class="tree-node leaf">참외 <span class="tree-code">001001002</span></span></li>
                <li><span class="tree-node leaf">복숭아 <span class="tree-code">001001003</span></span></li>
              </ul>
            </li>
            <li><span class="tree-node open">수입과일 <span class="tree-code">001002</span></span>
              <ul>
                <li><span class="tree-node leaf">망고 <span class="tree-code">001002001</span></span></li>
                <li><span class="tree-node leaf">바나나 <span class="tree-code">001002002</span></span></li>
              </ul>
            </li>
            <li><span class="tree-node leaf">선물세트 <span class="tree-code">001003</span></span></li>
            <li><span class="tree-node leaf">못난이/알뜰과일 <span class="tree-code">001004</span></span></li>
          </ul>
        </li>
        <li><span class="tree-node open">채소 <span class="tree-code">002</span></span>
          <ul>
            <li><span class="tree-node leaf">샐러드채소 <span class="tree-code">002001</span></span></li>
            <li><span class="tree-node leaf">구황작물 <span class="tree-code">002002</span></span></li>
          </ul>
        </li>
        <li><span class="tree-node leaf">정기배송 <span class="tree-code">003</span></span></li>
      </ul>
    """
    product_rows = """
      <tr><td class="center"><input type="checkbox"></td><td class="center">1</td><td><div class="thumb">IMG</div></td><td><a class="mini-link" href="#">프리미엄 설향 딸기 1kg</a></td><td class="center">18,900원</td><td class="center">42</td><td class="center">정상</td><td class="center">노출함</td><td class="center">노출함</td></tr>
      <tr><td class="center"><input type="checkbox"></td><td class="center">2</td><td><div class="thumb">IMG</div></td><td><a class="mini-link" href="#">산지직송 금실 딸기 750g</a></td><td class="center">16,500원</td><td class="center">18</td><td class="center">정상</td><td class="center">노출함</td><td class="center">노출함</td></tr>
      <tr><td class="center"><input type="checkbox"></td><td class="center">3</td><td><div class="thumb">IMG</div></td><td><a class="mini-link" href="#">딸기 혼합 선물박스 2kg</a></td><td class="center">39,800원</td><td class="center">7</td><td class="center">품절임박</td><td class="center">노출함</td><td class="center">노출함</td></tr>
    """
    return f"""
    <section class="godo-category-page">
      <div class="godo-category-header">
        <div>
          <div class="godo-crumb">상품 &gt; 상품 분류 관리 &gt; 카테고리 관리</div>
          <h1>카테고리 관리</h1>
        </div>
        <div class="godo-inline">
          <a class="small-btn" href="{display_href}">분류 설정 관리</a>
          <a class="small-btn" href="{templates_href}">속성 템플릿</a>
          <a class="small-btn godo-red" href="#">저장</a>
        </div>
      </div>

      <div class="godo-toolbar">
        <div class="muted">좌측 트리에서 카테고리를 선택하면 우측에서 카테고리 정보, 테마, 추천상품, 상단 영역, SEO를 한 번에 관리합니다.</div>
        <div class="godo-inline"><span class="tag">최대 4뎁스</span><span class="tag">선택: 딸기</span><span class="tag">상품 38개 연결</span></div>
      </div>

      <div class="godo-layout">
        <aside>
          <div class="category-create-actions">
            <a class="small-btn" href="#category-detail">1차 카테고리 생성</a>
            <a class="small-btn" href="#category-detail">하위 카테고리 생성</a>
          </div>
          <div class="category-panel">
            <div class="category-panel-menu">
              <span class="tree-icon">F</span>
              <span class="muted">카테고리</span>
              <span class="tree-tool" title="전체열기">＋</span>
              <span class="tree-tool" title="전체닫기">－</span>
              <span class="tree-tool" title="새로고침">↻</span>
              <span class="tree-tool" title="이름변경">이름</span>
              <span class="tree-tool" title="삭제">삭제</span>
            </div>
            <div class="category-tree">{tree}</div>
          </div>
        </aside>

        <div class="category-detail-info" id="category-detail">
          <div class="table-title">
            <span>카테고리 정보</span>
            <span class="depth-toggle"><a class="small-btn" href="{merchandising_href}">상품진열</a><a class="small-btn" href="#">닫힘</a></span>
          </div>
          <table class="godo-table">
            <colgroup><col style="width:170px"><col><col style="width:170px"><col></colgroup>
            <tbody>
              <tr><th>현재 카테고리 <a class="small-btn" href="#">삭제</a></th><td colspan="3"><div>과일 &gt; 제철과일 &gt; 딸기</div><div class="godo-inline spacer-top"><a class="small-btn" href="#" target="_blank">화면바로보기</a><a class="small-btn godo-red" href="#">주소복사</a><a class="small-btn" href="{product_list_href}">연결상품 보기</a></div></td></tr>
              <tr><th>등록 상품수</th><td colspan="3">38개가 등록되어 있습니다. <span class="muted">(하위 카테고리까지 포함)</span></td></tr>
              <tr><th class="require">카테고리명</th><td colspan="3"><div class="godo-inline"><input class="godo-input wide" value="딸기"><span class="muted">현재 카테고리 코드 : 001001001</span><span class="status ok">2/30</span></div><div class="notice-info">기본적으로 입력된 텍스트가 쇼핑몰 카테고리명으로 노출됩니다. 이미지로 노출하려면 아래 카테고리 이미지를 등록합니다.</div></td></tr>
              <tr><th>PC쇼핑몰<br>노출상태</th><td colspan="3"><label class="radio"><input type="radio" checked>노출함</label><label class="radio"><input type="radio">노출안함</label></td></tr>
              <tr><th>모바일쇼핑몰<br>노출상태</th><td colspan="3"><label class="radio"><input type="radio" checked>노출함</label><label class="radio"><input type="radio">노출안함</label></td></tr>
              <tr><th>PC쇼핑몰<br>카테고리 이미지 등록</th><td><label class="check"><input type="checkbox">모바일 쇼핑몰과 동일 적용</label><div class="filebox spacer-top"><span class="filebtn">찾아보기</span><span class="filename"></span></div></td><th>PC쇼핑몰<br>마우스오버 이미지 등록</th><td><div class="filebox"><span class="filebtn">찾아보기</span><span class="filename"></span></div></td></tr>
              <tr><th>모바일쇼핑몰<br>카테고리 이미지 등록</th><td colspan="3"><div class="filebox"><span class="filebtn">찾아보기</span><span class="filename"></span></div></td></tr>
              <tr><th>접근 권한</th><td colspan="3"><label class="radio"><input type="radio" checked>전체(회원+비회원)</label><label class="radio"><input type="radio">회원전용</label><label class="radio"><input type="radio">특정 회원등급</label><a class="small-btn" href="#">회원등급 선택</a><label class="check"><input type="checkbox">하위 카테고리 동일 적용</label></td></tr>
              <tr><th>상품진열 타입</th><td colspan="3"><div class="godo-inline"><label class="radio"><input type="radio" checked>자동진열</label><label class="radio"><input type="radio">수동진열</label><select class="godo-select"><option>최근 등록 상품 위로</option><option>판매량 높은 상품 위로</option><option>판매가 낮은 상품 위로</option><option>리뷰 많은 상품 위로</option></select></div><div class="notice-info">수동진열 선택 시 카테고리페이지 상품진열에서 진열순서를 별도로 설정합니다.</div></td></tr>
              <tr><th>PC쇼핑몰<br>테마선택</th><td><select class="godo-select"><option>과일 카테고리 갤러리형</option></select> <a class="small-btn dark" href="#">테마 등록</a></td><th>모바일쇼핑몰<br>테마선택</th><td><select class="godo-select"><option>과일 카테고리 리스트형</option></select> <a class="small-btn dark" href="#">테마 등록</a></td></tr>
            </tbody>
          </table>

          <div class="godo-theme-grid">
            <div>
              <div class="table-title"><span>선택된 PC쇼핑몰 테마 정보</span><a class="small-btn" href="#">닫힘</a></div>
              <table class="godo-table"><tbody><tr><th>테마명</th><td>과일 카테고리 갤러리형 <a class="small-btn" href="#">수정</a></td></tr><tr><th>이미지 설정</th><td>리스트이미지 320px</td></tr><tr><th>상품 노출 개수</th><td>가로 4 X 세로 5</td></tr><tr><th>품절상품 노출</th><td>예, 목록 하단으로 진열</td></tr><tr><th>노출항목 설정</th><td>이미지, 상품명, 판매가, 할인율, 리뷰수, 배송뱃지</td></tr><tr><th>디스플레이 유형</th><td>갤러리형</td></tr></tbody></table>
            </div>
            <div>
              <div class="table-title"><span>선택된 모바일쇼핑몰 테마 정보</span><a class="small-btn" href="#">닫힘</a></div>
              <table class="godo-table"><tbody><tr><th>테마명</th><td>과일 카테고리 리스트형 <a class="small-btn" href="#">수정</a></td></tr><tr><th>이미지 설정</th><td>리스트이미지 180px</td></tr><tr><th>상품 노출 개수</th><td>가로 2 X 세로 10</td></tr><tr><th>품절상품 노출</th><td>예, SOLD OUT 뱃지 노출</td></tr><tr><th>노출항목 설정</th><td>이미지, 상품명, 판매가, 리뷰수, 오늘출발</td></tr><tr><th>디스플레이 유형</th><td>리스트형</td></tr></tbody></table>
            </div>
          </div>

          <div class="table-title"><span>추천상품 정보</span><a class="small-btn" href="#">닫힘</a></div>
          <table class="godo-table">
            <tbody>
              <tr><th>적용범위</th><td colspan="3"><label class="check"><input type="checkbox">하위 카테고리 동일 적용</label></td></tr>
              <tr><th>PC쇼핑몰<br>노출상태</th><td colspan="3"><label class="radio"><input type="radio" checked>노출함</label><label class="radio"><input type="radio">노출안함</label></td></tr>
              <tr><th>모바일쇼핑몰<br>노출상태</th><td colspan="3"><label class="radio"><input type="radio" checked>노출함</label><label class="radio"><input type="radio">노출안함</label></td></tr>
              <tr><th>상품진열 타입</th><td colspan="3"><label class="radio"><input type="radio" checked>자동진열</label><label class="radio"><input type="radio">수동진열</label><select class="godo-select"><option>판매량 높은 상품 위로</option><option>리뷰 많은 상품 위로</option><option>최근 등록 상품 위로</option></select></td></tr>
              <tr><th>PC쇼핑몰<br>테마선택</th><td><select class="godo-select"><option>추천상품 갤러리형</option></select></td><th>모바일쇼핑몰<br>테마선택</th><td><select class="godo-select"><option>추천상품 2열형</option></select></td></tr>
            </tbody>
          </table>

          <div class="table-title"><span>선택된 추천상품</span><span class="depth-toggle"><a class="small-btn" href="#">선택 삭제</a><a class="small-btn" href="{product_list_href}">상품 선택</a></span></div>
          <table class="admin-table recommend-table">
            <thead><tr><th class="center"><input type="checkbox"></th><th class="center">번호</th><th>이미지</th><th>상품명</th><th class="center">판매가</th><th class="center">재고</th><th class="center">품절상태</th><th class="center">PC쇼핑몰 노출상태</th><th class="center">모바일쇼핑몰 노출상태</th></tr></thead>
            <tbody>{product_rows}</tbody>
          </table>

          <div class="table-title mgt35"><span>카테고리 네비게이션 상단 영역 꾸미기</span><a class="small-btn" href="#">닫힘</a></div>
          <div class="editor-tabs"><a class="active" href="#">PC쇼핑몰 상세 설명</a><a href="#">모바일쇼핑몰 상세 설명</a><label class="check"><input type="checkbox" checked>PC/모바일 상세설명 동일사용</label></div>
          <div class="editor-box">딸기 카테고리 상단에 노출되는 시즌 배너와 문구를 작성합니다.<br>예: 오늘 수확한 설향 딸기, 당일 선별 후 새벽배송으로 받아보세요.</div>

          <div class="table-title mgt35"><span>카테고리 추천 상품 상단 영역 꾸미기</span><a class="small-btn" href="#">닫힘</a></div>
          <div class="editor-tabs"><a class="active" href="#">PC쇼핑몰 상세 설명</a><a href="#">모바일쇼핑몰 상세 설명</a><label class="check"><input type="checkbox" checked>PC/모바일 상세설명 동일사용</label></div>
          <div class="editor-box">추천상품 영역 위에 노출할 큐레이션 문구를 작성합니다.<br>예: 리뷰가 좋은 딸기만 모았습니다. 품종, 산지, 중량을 비교해보세요.</div>

          <div class="table-title mgt35"><span>카테고리 리스트 상단 영역 꾸미기</span><a class="small-btn" href="#">닫힘</a></div>
          <div class="editor-tabs"><a class="active" href="#">PC쇼핑몰 상세 설명</a><a href="#">모바일쇼핑몰 상세 설명</a><label class="check"><input type="checkbox" checked>PC/모바일 상세설명 동일사용</label></div>
          <div class="editor-box">상품 리스트 바로 위에 노출할 안내를 작성합니다.<br>예: 신선도 유지를 위해 딸기는 수령 즉시 냉장 보관하고 2일 이내 섭취를 권장합니다.</div>

          <div class="table-title mgt35"><span>카테고리 개별 SEO 태그 설정</span><span class="depth-toggle"><a class="small-btn" href="#">치환코드 보기</a><a class="small-btn" href="#">닫힘</a></span></div>
          <table class="godo-table">
            <tbody>
              <tr><th>개별 설정 사용여부</th><td><label class="radio"><input type="radio" checked>사용함</label><label class="radio"><input type="radio">사용안함</label><div class="notice-info">사용함 선택 시 기본 SEO 설정보다 카테고리 개별 설정이 우선 적용됩니다.</div></td></tr>
              <tr><th>타이틀(Title)</th><td><input class="godo-input full" value="제철 딸기 | 산지직송 신선과일"></td></tr>
              <tr><th>메타태그 설명</th><td><input class="godo-input full" value="설향, 금실 등 제철 딸기를 산지별, 중량별로 비교하고 신선하게 받아보세요."></td></tr>
              <tr><th>메타태그 키워드</th><td><input class="godo-input full" value="딸기, 설향딸기, 금실딸기, 제철과일, 산지직송"></td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <div class="info-box">
        <h3>안내</h3>
        <p><strong>카테고리 순서 변경</strong> : 좌측 트리에서 카테고리를 드래그하여 원하는 위치에 놓으면 순서를 변경합니다. 4차 카테고리를 초과하는 이동은 제한됩니다.</p>
        <p><strong>등록 상품수</strong> : 현재 선택된 카테고리에 연결된 상품 수이며, 하위 카테고리 상품까지 포함합니다.</p>
        <p><strong>카테고리 이미지</strong> : 텍스트 대신 이미지로 카테고리를 노출할 때 사용합니다. 과일 커머스에서는 시즌 배너, 품종 이미지, 산지 안내 이미지를 함께 관리합니다.</p>
      </div>
    </section>
    <div class="floating-save"><a class="small-btn godo-red" href="#">저장</a><a class="small-btn" href="#top">UP</a><a class="small-btn" href="#category-detail">DOWN</a></div>
    """


def render_queue(page: dict[str, str]) -> str:
    urgent = [("SLA 초과", "3건", "24시간을 넘긴 문의/검토"), ("민감정보 포함", "5건", "답변 전 마스킹 필요"), ("담당자 미배정", "4건", "즉시 재배정 필요"), ("재검토 요청", "2건", "사용자 이의제기 포함")]
    return "".join([
        render_fields("우선순위 기준", urgent, "s8", "큐 정렬 기준"),
        render_checklist(page),
        render_activity(page),
        render_related(page),
        render_table(page),
    ])


def render_list(page: dict[str, str]) -> str:
    if page["slug"] == "category-list":
        return render_category_tree_admin(page)
    if page["slug"] == "product-list":
        return render_fruit_product_list_admin(page)
    return "".join([
        render_fields("검색/필터", filters_for(page), "s8", "운영자가 조건 검색과 상태 점검을 수행하는 영역"),
        render_checklist(page),
        render_activity(page),
        render_related(page),
        render_table(page),
    ])

def render_form(page: dict[str, str]) -> str:
    preview_rows = [("필수값 충족", "완료", "미입력 0건"), ("정책 위반", "경고 1건", "상세정보 길이 부족"), ("연결 화면 영향", "상품 목록/상세 반영", "노출 정책 재검증"), ("저장 옵션", "임시저장 / 승인요청 / 즉시반영", "권한별 분기")]
    parent_slug = ACTIVE_PARENT_SLUG.get(page["slug"], hero_actions(page)[0][1])
    form_rows = []
    for group, rows in form_groups_for(page):
        cells = "".join([f'<div class="field"><label>{escape(k)}</label><strong>{escape(v)}</strong></div>' for k, v in rows])
        form_rows.append(f'<tr><th>{escape(group)}</th><td><div class="split2">{cells}</div></td></tr>')
    validation = "".join([f'<div class="field"><label>{escape(label)}</label><strong>{escape(value)}</strong><em>{escape(desc)}</em></div>' for label, value, desc in preview_rows])
    header = card(
        "편집 헤더",
        f'<div class="toolbar"><div class="toolbar-left"><span class="tag">상위 화면: {escape(PAGE_BY_SLUG[parent_slug]["title"])}</span><span class="tag">임시저장 가능</span><span class="tag">저장 전 검증</span></div><div class="toolbar-right"><a class="small-btn" href="{href(page, parent_slug)}">목록으로</a><a class="small-btn" href="#">미리보기</a><a class="small-btn" href="#">임시저장</a><a class="small-btn primary" href="#">저장</a></div></div>',
        "s12",
    )
    panel = (
        f'<section class="card s12 tab-card">'
        f'<div class="tabs-nav"><a class="active" href="#">입력 정보</a><a href="#">검증 결과</a><a href="#">연결 화면</a><a href="#">변경 이력</a></div>'
        f'<div class="tab-panel"><table class="section-table">{"".join(form_rows)}'
        f'<tr><th>저장 전 검증</th><td><div class="split2">{validation}</div></td></tr>'
        f'</table><div class="sticky-save"><div class="save-box"><span class="muted">등록/수정 화면은 목록에서 진입하고 저장 후 상위 목록으로 돌아갑니다.</span><a class="small-btn" href="{href(page, parent_slug)}">취소</a><a class="small-btn dark" href="#">저장</a></div></div></div></section>'
    )
    return "".join([
        header,
        panel,
        render_activity(page),
        render_checklist(page),
        render_table(page, "연결 기준 데이터", "입력값이 참조하는 기존 데이터"),
    ])


def render_detail(page: dict[str, str]) -> str:
    if page["slug"] == "product-detail":
        return render_fruit_product_detail_admin(page)
    tabs = "".join([f'<span class="chip">{escape(name)}</span>' for name in ["운영 상태", "정책 점검", "연결 화면", "변경 이력"]])
    return "".join([
        render_generic_detail_tabs(page),
        render_summary(page),
        card("주요 처리", f'<div class="chips">{tabs}</div><p>상태 변경, 노출 제어, 답변/블라인드 처리, 변경 이력을 한 화면에서 확인합니다.</p>', "s7"),
        render_activity(page),
        render_related(page),
        render_table(page, "연결 데이터", "상품, 리뷰, Q&A 화면과 연결된 운영 데이터"),
    ])

def render_workspace(page: dict[str, str]) -> str:
    product_tab_slugs = {"product-basic-info", "product-specs", "product-sales-info", "product-benefits", "product-images", "product-options-inventory", "product-description", "product-related", "product-visibility", "product-guide", "product-seo"}
    if page["slug"] in product_tab_slugs:
        return render_fruit_product_workspace_tab(page)
    return "".join([
        render_modules(page),
        render_policy(page),
        render_activity(page),
        render_checklist(page),
        render_table(page),
    ])

def render_settings(page: dict[str, str]) -> str:
    settings_rows = [("기본값 적용 범위", "전체 운영 상품/리뷰/Q&A", "예외 상품 별도 관리"), ("자동화 규칙", "조건 충족 시 자동 반영", "수동 override 허용"), ("권한 정책", "파트별 수정 권한 분리", "승인자 필수"), ("롤백 기준", "최근 반영본 기준 즉시 복구", "배치 작업 포함")]
    return "".join([
        render_fields("정책 기본값", settings_rows, "s8", "운영 기준값"),
        render_policy(page),
        render_activity(page),
        render_checklist(page),
        render_table(page, "정책 적용 대상", "이 정책과 연결된 운영 데이터"),
    ])


def render_history(page: dict[str, str]) -> str:
    lines = "".join([f"<li>{escape(line)}</li>" for line in ["가격 변경은 판매 정보와 전시 혜택 문구에 동시에 영향", "노출 상태 변경 시 카테고리 목록과 추천 영역에서 즉시 반영", "상세정보 수정 시 모바일/PC 미리보기 모두 재생성"]])
    return "".join([
        card("변경 영향 요약", f'<ul class="timeline">{lines}</ul>', "s4"),
        render_activity(page),
        render_checklist(page),
        render_table(page, "감사 로그", "변경 전후 비교 중심"),
    ])


def render_bulk(page: dict[str, str]) -> str:
    rows = [("대상 선택", "저장 필터/엑셀 업로드/수동 선택", "사전 미리보기 제공"), ("검증 단계", "정책 충돌/권한/필수값 확인", "실패 행별 사유 제공"), ("실행 방식", "즉시 / 예약", "야간 작업 지원"), ("복구 방식", "작업 단위 롤백", "최근 성공본 기준")]
    return "".join([
        render_fields("일괄 작업 설정", rows, "s8", "대량 작업 가드레일"),
        render_policy(page),
        render_activity(page),
        render_checklist(page),
        render_table(page, "최근 일괄 작업", "작업 상태와 실패 사유"),
    ])


def render_body(page: dict[str, str]) -> str:
    if page["slug"] == "category-list":
        return f"""<div class="shell">
  {render_sidebar(page)}
  <main class="main">
    {render_category_tree_admin(page)}
  </main>
</div>"""
    content = {
        "dashboard": render_dashboard,
        "queue": render_queue,
        "list": render_list,
        "form": render_form,
        "detail": render_detail,
        "workspace": render_workspace,
        "settings": render_settings,
        "history": render_history,
        "bulk": render_bulk,
    }[page["kind"]](page)
    product_plain_pages = {"category-list", "product-list", "product-detail", "product-basic-info", "product-specs", "product-sales-info", "product-benefits", "product-images", "product-options-inventory", "product-description", "product-related", "product-visibility", "product-guide", "product-seo"}
    stats_block = "" if page["slug"] in product_plain_pages else render_stats(page)
    if page["kind"] in {"dashboard", "queue", "list", "form", "detail", "workspace", "settings", "history", "bulk"}:
        return f"""<div class="shell">
  {render_sidebar(page)}
  <main class="main">
    {render_topbar(page)}
    {render_hero(page)}
    <div class="grid">
      {stats_block}
      {content}
    </div>
  </main>
</div>"""
    return ""

def render_index() -> str:
    cards = []
    for key, label in SECTIONS:
        pages = [p for p in PAGES if p["section"] == key]
        links = "".join([f'<li><a href="{href(None, p["slug"])}">{escape(p["title"])}</a></li>' for p in pages])
        cards.append(f'<a class="icard" href="{href(None, pages[0]["slug"])}"><h3>{escape(label)}</h3><p>{len(pages)}개 페이지 · 실제 운영형 정보 블록 포함</p><ul>{links}</ul></a>')
    body = f"""<div class="main" style="max-width:1480px;margin:0 auto;padding:34px 24px 60px">
  <section class="hero">
    <div class="crumb">OUPUT / BACKOFFICE</div>
    <div class="hero-head"><h1>Commerce Backoffice HTML Output</h1><span class="status ok">52개 산출물</span></div>
    <p>주문, 결제는 제외하고 상품, 품목, 카테고리, 전시, 리뷰, Q&amp;A 운영을 실제 과일 커머스 백오피스 수준의 정보 구조로 정리한 HTML 묶음입니다.</p>
    <div class="actions">
      <a class="btn primary" href="{href(None, 'operating-dashboard')}">운영 대시보드</a>
      <a class="btn" href="{href(None, 'product-list')}">상품 목록</a>
      <a class="btn" href="{href(None, 'review-list')}">리뷰 목록</a>
      <a class="btn" href="{href(None, 'qna-list')}">Q&amp;A 목록</a>
    </div>
  </section>
  <section class="index">{''.join(cards)}</section>
</div>"""
    return html_page("Commerce Backoffice Output", body, asset_href(None, "styles.css"))


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "styles.css").write_text(STYLE.strip() + "\n", encoding="utf-8")
    for page in PAGES:
        path = out_path(page)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html_page(f"{page['title']} | Commerce Backoffice", render_body(page), asset_href(page, "styles.css")), encoding="utf-8")
    (OUT / "index.html").write_text(render_index(), encoding="utf-8")


if __name__ == "__main__":
    main()
