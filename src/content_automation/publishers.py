from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from .logging_utils import append_jsonl
from .models import Asset, Channel, ContentItem, DeliveryPath, PublishAttempt, new_id
from .settings import Settings


class Publisher(Protocol):
    channel: Channel

    def publish(self, content: ContentItem, assets: list[Asset]) -> PublishAttempt:
        ...


@dataclass
class StubPublisher:
    channel: Channel
    settings: Settings

    def publish(self, content: ContentItem, assets: list[Asset]) -> PublishAttempt:
        fail_config = self.settings.harness_fail_publish.strip().lower()
        should_fail = fail_config in {"1", "true", "all"} or self.channel.value in {
            part.strip().lower() for part in fail_config.split(",") if part.strip()
        }
        if should_fail:
            append_jsonl(
                self.settings.paths.logs_publish / f"{self.channel.value}.jsonl",
                {
                    "event": "publish_injected_failure",
                    "channel": self.channel.value,
                    "content_id": content.content_id,
                },
            )
            raise RuntimeError(f"Injected publish failure for {self.channel.value}")
        attempt = PublishAttempt(
            attempt_id=new_id("attempt"),
            content_id=content.content_id,
            channel=self.channel,
            delivery_path=DeliveryPath.OFFICIAL_API,
            status="stubbed",
            attempt_number=1,
            response_summary=f"{self.channel.value} publisher not implemented yet",
        )
        append_jsonl(
            self.settings.paths.logs_publish / f"{self.channel.value}.jsonl",
            {"event": "publish_stub", "content": content.to_dict(), "assets": [asset.to_dict() for asset in assets], "attempt": attempt.to_dict()},
        )
        return attempt


def build_publishers(settings: Settings) -> dict[Channel, Publisher]:
    return {
        Channel.INSTAGRAM: StubPublisher(Channel.INSTAGRAM, settings),
        Channel.THREADS: StubPublisher(Channel.THREADS, settings),
        Channel.WEBSITE: StubPublisher(Channel.WEBSITE, settings),
        Channel.LINKEDIN: StubPublisher(Channel.LINKEDIN, settings),
        Channel.LINE: StubPublisher(Channel.LINE, settings),
    }
