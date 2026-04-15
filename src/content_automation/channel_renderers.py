from __future__ import annotations

from functools import lru_cache
from html import escape
from pathlib import Path
from typing import Any

from .models import Channel, ContentItem


class ChannelRendererService:
    """Render channel HTML from fixed templates plus content bindings."""

    def __init__(self) -> None:
        self.template_dir = Path(__file__).resolve().parent / "templates" / "channels"

    def render_all(self, content: ContentItem) -> dict[str, dict[str, str]]:
        return {
            Channel.WEBSITE.value: self._render_website(content),
            Channel.LINKEDIN.value: self._render_linkedin(content),
            Channel.THREADS.value: self._render_threads(content),
            Channel.INSTAGRAM.value: self._render_instagram(content),
            Channel.LINE.value: self._render_line(content),
        }

    def _render_website(self, content: ContentItem) -> dict[str, str]:
        body = "\n".join(self._render_website_block(block) for block in content.content_blocks[1:])
        html = self._render_template(
            "website.html",
            {
                "title": escape(content.title),
                "summary": escape(content.summary),
                "format_family": escape(content.format_family),
                "lead_paragraph": escape(self._lead_paragraph(content)),
                "blocks": body,
                "cta": escape(content.cta),
            },
        )
        return {"html": html, "text": content.canonical_text}

    def _render_linkedin(self, content: ContentItem) -> dict[str, str]:
        cards = []
        for index, block in enumerate(self._section_blocks(content, limit=4), start=1):
            cards.append(
                '<section class="linkedin-card">'
                f'<span class="linkedin-index">{index:02d}</span>'
                f"<h2>{escape(str(block.get('heading', '')))}</h2>"
                f"<p>{escape(str(block.get('body', '')))}</p>"
                "</section>"
            )
        html = self._render_template(
            "linkedin.html",
            {
                "title": escape(content.title),
                "headline": escape(content.headline),
                "summary": escape(content.summary),
                "cards": "".join(cards),
                "cta": escape(content.cta),
            },
        )
        return {"html": html, "text": self._compact_text(content)}

    def _render_threads(self, content: ContentItem) -> dict[str, str]:
        cards = []
        for index, block in enumerate(self._section_blocks(content, limit=3), start=1):
            cards.append(
                f'<section class="threads-card" data-order="{index}">'
                f"<h2>{escape(str(block.get('heading', '')))}</h2>"
                f"<p>{escape(str(block.get('body', '')))}</p>"
                "</section>"
            )
        html = self._render_template(
            "threads.html",
            {
                "title": escape(content.title),
                "headline": escape(content.headline),
                "summary": escape(content.summary),
                "cards": "".join(cards),
                "cta": escape(content.cta),
            },
        )
        return {"html": html, "text": self._compact_text(content)}

    def _render_instagram(self, content: ContentItem) -> dict[str, str]:
        slides = []
        palette = ["tone-ember", "tone-sand", "tone-ink", "tone-sage", "tone-clay"]
        body_blocks = self._section_blocks(content, limit=4)

        slides.append(
            '<section class="ig-slide ig-slide-cover" data-slide="1" data-kind="cover">'
            '<div class="ig-slide-shell">'
            '<header class="ig-slide-header">'
            '<span class="ig-slide-chip">저장형 카드뉴스</span>'
            '<span class="ig-slide-counter">01</span>'
            "</header>"
            '<div class="ig-slide-body">'
            f'<p class="ig-slide-summary">{escape(content.summary)}</p>'
            f"<h1>{escape(content.title)}</h1>"
            '<div class="ig-slide-accent"></div>'
            "</div>"
            '<footer class="ig-slide-footer">'
            '<span>문제 진단</span><span>계속 넘겨보세요</span>'
            "</footer>"
            "</div>"
            "</section>"
        )

        for index, block in enumerate(body_blocks, start=2):
            tone = palette[(index - 2) % len(palette)]
            slides.append(
                f'<section class="ig-slide {tone}" data-slide="{index}" data-kind="body">'
                '<div class="ig-slide-shell">'
                '<header class="ig-slide-header">'
                '<span class="ig-slide-chip">핵심 구조</span>'
                f'<span class="ig-slide-counter">{index:02d}</span>'
                "</header>"
                '<div class="ig-slide-body">'
                f"<h2>{escape(str(block.get('heading', '')))}</h2>"
                f"<p>{escape(self._instagram_body_text(str(block.get('body', ''))))}</p>"
                "</div>"
                "</div>"
                "</section>"
            )
        final_index = len(slides) + 1
        slides.append(
            f'<section class="ig-slide ig-slide-tail" data-slide="{final_index}" data-kind="cta">'
            '<div class="ig-slide-shell">'
            '<header class="ig-slide-header">'
            '<span class="ig-slide-chip">다음 액션</span>'
            f'<span class="ig-slide-counter">{final_index:02d}</span>'
            "</header>"
            '<div class="ig-slide-body">'
            f"<h2>{escape(content.cta)}</h2>"
            "<p>훅, 해석, 실행 문장이 한 흐름으로 이어져야 저장과 공유로 넘어갑니다.</p>"
            "</div>"
            '<footer class="ig-slide-footer">'
            '<span>1080 x 1350</span><span>캡처 준비 완료</span>'
            "</footer>"
            "</div>"
            "</section>"
        )
        html = self._render_template(
            "instagram.html",
            {
                "title": escape(content.title),
                "slides": "".join(slides),
            },
        )
        return {"html": html, "text": self._compact_text(content)}

    def _render_line(self, content: ContentItem) -> dict[str, str]:
        first_block = content.content_blocks[0] if content.content_blocks else {"heading": content.headline, "body": content.summary}
        html = self._render_template(
            "line.html",
            {
                "title": escape(content.title),
                "headline": escape(content.headline),
                "first_heading": escape(str(first_block.get("heading", ""))),
                "first_body": escape(str(first_block.get("body", ""))),
                "cta": escape(content.cta),
            },
        )
        return {"html": html, "text": self._compact_text(content)}

    def _render_website_block(self, block: dict[str, Any]) -> str:
        block_type = str(block.get("type", "section"))
        heading = escape(str(block.get("heading", "")))
        body = escape(str(block.get("body", "")))
        if block_type == "cta":
            return (
                '<section class="website-block website-block-cta">'
                f"<h2>{heading}</h2>"
                f"<p>{body}</p>"
                "</section>"
            )
        return (
            f'<section class="website-block website-block-{escape(block_type)}" data-block="{escape(block_type)}">'
            f"<h2>{heading}</h2>"
            f"<p>{body}</p>"
            "</section>"
        )

    def _lead_paragraph(self, content: ContentItem) -> str:
        for block in content.content_blocks:
            body = str(block.get("body", "")).strip()
            if body:
                return body
        return content.summary

    def _section_blocks(self, content: ContentItem, *, limit: int | None = None) -> list[dict[str, Any]]:
        blocks = [block for block in content.content_blocks if str(block.get("type", "")) == "section"]
        if not blocks:
            blocks = content.content_blocks[:]
        if limit is None:
            return blocks
        return blocks[:limit]

    def _compact_text(self, content: ContentItem) -> str:
        lines = [content.headline, content.summary]
        for block in content.content_blocks[:3]:
            heading = str(block.get("heading", "")).strip()
            body = str(block.get("body", "")).strip()
            if heading:
                lines.append(heading)
            if body:
                lines.append(body)
        lines.append(content.cta)
        return "\n".join(line for line in lines if line.strip())

    def _instagram_body_text(self, body: str) -> str:
        compact = " ".join(body.split())
        if len(compact) <= 220:
            return compact
        return compact[:217].rstrip() + "..."

    def _render_template(self, template_name: str, context: dict[str, str]) -> str:
        template = self._load_template(template_name)
        html = template
        for key, value in context.items():
            html = html.replace(f"{{{{{key}}}}}", value)
        return html

    @lru_cache(maxsize=None)
    def _load_template(self, template_name: str) -> str:
        return (self.template_dir / template_name).read_text(encoding="utf-8")
