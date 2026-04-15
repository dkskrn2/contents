from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any
from uuid import uuid4


def utcnow_iso() -> str:
    return datetime.utcnow().replace(microsecond=0).isoformat() + "Z"


class Channel(str, Enum):
    INSTAGRAM = "instagram"
    THREADS = "threads"
    WEBSITE = "website"
    LINKEDIN = "linkedin"
    LINE = "line"


class SourceStatus(str, Enum):
    DISCOVERED = "discovered"
    ANALYZED = "analyzed"
    REJECTED = "rejected"


class ContentStatus(str, Enum):
    DISCOVERED = "discovered"
    ANALYZED = "analyzed"
    BRIEFED = "briefed"
    DRAFTED = "drafted"
    RENDERED = "rendered"
    AWAITING_APPROVAL = "awaiting_approval"
    REVISION_REQUESTED = "revision_requested"
    APPROVED = "approved"
    SCHEDULED = "scheduled"
    PARTIALLY_PUBLISHED = "partially_published"
    PUBLISHED = "published"
    FAILED = "failed"
    QUARANTINED = "quarantined"


class ApprovalStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REVISION_REQUESTED = "revision_requested"
    REJECTED = "rejected"


class DeliveryPath(str, Enum):
    OFFICIAL_API = "official_api"
    BROWSER_FALLBACK = "browser_fallback"


@dataclass
class SourceItem:
    source_id: str
    source_type: str
    source_url: str
    author: str
    published_at: str
    language: str
    raw_excerpt: str
    topic_hint: list[str]
    platform_hint: list[str]
    collection_method: str = ""
    report_status: str = ""
    digest_url: str = ""
    report_json_path: str = ""
    report_md_path: str = ""
    raw_capture_path: str = ""
    status: SourceStatus = SourceStatus.DISCOVERED
    ingested_at: str = field(default_factory=utcnow_iso)

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["status"] = self.status.value
        return data


@dataclass
class PatternSignal:
    source_id: str
    topic: str
    angle: str
    hook_type: str
    format_type: str
    evidence_type: str
    tone: str
    visual_style: str
    cta_type: str
    estimated_depth: str
    summary: str
    channel_fit: list[str]
    confidence: float
    extracted_at: str = field(default_factory=utcnow_iso)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class Brief:
    brief_id: str
    goal: str
    audience: list[str]
    topic: str
    angle: str
    hook: str
    core_message: str
    cta: str
    format_family: str
    channel_plan: list[str]
    score: float = 0.0
    created_at: str = field(default_factory=utcnow_iso)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ContentItem:
    content_id: str
    title: str
    headline: str
    summary: str
    cta: str
    primary_channel: Channel
    channel_targets: list[Channel]
    format_family: str
    body_markdown: str = ""
    content_blocks: list[dict[str, Any]] = field(default_factory=list)
    canonical_text: str = ""
    channel_renders: dict[str, dict[str, str]] = field(default_factory=dict)
    status: ContentStatus = ContentStatus.DRAFTED
    approval_status: ApprovalStatus = ApprovalStatus.PENDING
    revision_number: int = 0
    created_at: str = field(default_factory=utcnow_iso)

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["primary_channel"] = self.primary_channel.value
        data["channel_targets"] = [channel.value for channel in self.channel_targets]
        data["status"] = self.status.value
        data["approval_status"] = self.approval_status.value
        return data


@dataclass
class Asset:
    asset_id: str
    content_id: str
    provider: str
    asset_type: str
    local_path: str
    hosted_url: str = ""
    checksum: str = ""
    provenance: str = ""
    created_at: str = field(default_factory=utcnow_iso)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class PublishAttempt:
    attempt_id: str
    content_id: str
    channel: Channel
    delivery_path: DeliveryPath
    status: str
    attempt_number: int
    started_at: str = field(default_factory=utcnow_iso)
    finished_at: str = ""
    external_post_id: str = ""
    response_summary: str = ""

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["channel"] = self.channel.value
        data["delivery_path"] = self.delivery_path.value
        return data


@dataclass
class FailureRecord:
    failure_id: str
    content_id: str
    scope: str
    step_name: str
    error_type: str
    message: str
    retry_count: int
    occurred_at: str = field(default_factory=utcnow_iso)
    stderr_summary: str = ""
    selector_snapshot: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def new_id(prefix: str) -> str:
    return f"{prefix}_{uuid4().hex[:10]}"
