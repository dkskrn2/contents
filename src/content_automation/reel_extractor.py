from __future__ import annotations

from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from .logging_utils import append_jsonl, write_json
from .models import utcnow_iso
from .settings import Settings


@dataclass
class ReelExtractionJob:
    source_id: str
    source_url: str
    caption_text: str
    language: str = "other"
    platform: str = "instagram"


@dataclass
class ReelExtractionResult:
    source_id: str
    source_url: str
    platform: str
    caption_text: str
    cover_text: str
    ocr_text: list[str]
    speech_transcript: str
    merged_text: str
    post_type: str
    language: str
    status: str
    warnings: list[str] = field(default_factory=list)
    extracted_at: str = field(default_factory=utcnow_iso)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class ReelExtractor:
    """Contract-first stub for future Instagram reel understanding.

    The real implementation should:
    1. open the reel page
    2. download the reel media or fetch the direct media URL
    3. capture cover image / early frames
    4. OCR the cover and sampled frames
    5. extract audio and run speech-to-text
    6. merge caption + OCR + STT into a single analysis text
    """

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.log_path = settings.paths.logs_browser / "reel_extractor.jsonl"

    def expected_video_path(self, job: ReelExtractionJob) -> Path:
        return self.settings.paths.downloads / f"{job.source_id}_reel.mp4"

    def expected_frames_dir(self, job: ReelExtractionJob) -> Path:
        return self.settings.paths.cache / "reel-frames" / job.source_id

    def expected_audio_path(self, job: ReelExtractionJob) -> Path:
        return self.settings.paths.cache / "reel-audio" / f"{job.source_id}.wav"

    def extract(self, job: ReelExtractionJob) -> dict[str, Any]:
        payload = {
            "event": "reel_extraction_requested",
            "source_id": job.source_id,
            "source_url": job.source_url,
            "video_path": str(self.expected_video_path(job)),
            "frames_dir": str(self.expected_frames_dir(job)),
            "audio_path": str(self.expected_audio_path(job)),
        }
        append_jsonl(self.log_path, payload)

        result = ReelExtractionResult(
            source_id=job.source_id,
            source_url=job.source_url,
            platform=job.platform,
            caption_text=job.caption_text,
            cover_text="",
            ocr_text=[],
            speech_transcript="",
            merged_text=job.caption_text,
            post_type="reel",
            language=job.language,
            status="partial",
            warnings=[
                "Reel extraction is not implemented yet.",
                "Current fallback uses caption_text only.",
            ],
        )
        export_path = self.settings.paths.exports / f"reel_extraction_{job.source_id}.json"
        write_json(export_path, result.to_dict())
        append_jsonl(
            self.log_path,
            {
                "event": "reel_extraction_stubbed",
                "source_id": job.source_id,
                "export_path": str(export_path),
            },
        )
        return {"export_path": str(export_path), "status": result.status}
