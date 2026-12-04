"""메이플스토리 공지 정보 조회 응답 모델.

이 파일은 tools/nexon_spec 으로 자동 생성되었습니다. 직접 고치지 말고 생성기를 다시 실행하세요.
원본 스펙: docs/nexon-openapi/maplestory/specs/notice.yaml
문서: docs/nexon-openapi/maplestory/notice.md

엔드포인트 응답 모델: CashshopNoticeDetail, CashshopNoticeList, EventNoticeDetail, EventNoticeList, NoticeDetail, NoticeList, UpdateNoticeDetail, UpdateNoticeList
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ._base import ApiModel

__all__ = ['NoticeList', 'NoticeListNotice', 'NoticeDetail', 'UpdateNoticeList', 'UpdateNoticeDetail', 'EventNoticeList', 'EventNoticeListEventNotice', 'EventNoticeDetail', 'CashshopNoticeList', 'CashshopNoticeListCashshopNotice', 'CashshopNoticeDetail']


@dataclass(kw_only=True)
class NoticeList(ApiModel):
    """공지사항 목록 조회 응답 (/maplestory/v1/notice)"""
    notice: list[NoticeListNotice] = field(default_factory=list)  # 공지 목록


@dataclass(kw_only=True)
class NoticeListNotice(ApiModel):
    """NoticeListNotice"""
    title: str | None = None  # 공지 제목
    url: str | None = None  # 공지 링크
    notice_id: int | None = None  # 공지 식별자
    date: str | None = None  # 공지 등록일(시) (KST)


@dataclass(kw_only=True)
class NoticeDetail(ApiModel):
    """공지사항 상세 조회 응답 (/maplestory/v1/notice/detail)"""
    title: str | None = None  # 공지 제목
    url: str | None = None  # 공지 링크
    contents: str | None = None  # 공지 본문
    date: str | None = None  # 공지 등록일(시) (KST)


@dataclass(kw_only=True)
class UpdateNoticeList(ApiModel):
    """업데이트 목록 조회 응답 (/maplestory/v1/notice-update)"""
    update_notice: list[NoticeListNotice] = field(default_factory=list)  # 공지 목록


@dataclass(kw_only=True)
class UpdateNoticeDetail(ApiModel):
    """업데이트 상세 조회 응답 (/maplestory/v1/notice-update/detail)"""
    title: str | None = None  # 공지 제목
    url: str | None = None  # 공지 링크
    contents: str | None = None  # 공지 본문
    date: str | None = None  # 공지 등록일(시) (KST)


@dataclass(kw_only=True)
class EventNoticeList(ApiModel):
    """진행 중 이벤트 목록 조회 응답 (/maplestory/v1/notice-event)"""
    event_notice: list[EventNoticeListEventNotice] = field(default_factory=list)  # 공지 목록


@dataclass(kw_only=True)
class EventNoticeListEventNotice(ApiModel):
    """EventNoticeListEventNotice"""
    title: str | None = None  # 공지 제목
    url: str | None = None  # 공지 링크
    notice_id: int | None = None  # 공지 식별자
    date: str | None = None  # 공지 등록일(시) (KST)
    date_event_start: str | None = None  # 이벤트 시작일(시) (KST)
    date_event_end: str | None = None  # 이벤트 종료일(시) (KST)


@dataclass(kw_only=True)
class EventNoticeDetail(ApiModel):
    """진행 중 이벤트 상세 조회 응답 (/maplestory/v1/notice-event/detail)"""
    title: str | None = None  # 공지 제목
    url: str | None = None  # 공지 링크
    contents: str | None = None  # 공지 본문
    date: str | None = None  # 공지 등록일(시) (KST)
    date_event_start: str | None = None  # 이벤트 시작일(시) (KST)
    date_event_end: str | None = None  # 이벤트 종료일(시) (KST)


@dataclass(kw_only=True)
class CashshopNoticeList(ApiModel):
    """캐시샵 공지 목록 조회 응답 (/maplestory/v1/notice-cashshop)"""
    cashshop_notice: list[CashshopNoticeListCashshopNotice] = field(default_factory=list)  # 공지 목록


@dataclass(kw_only=True)
class CashshopNoticeListCashshopNotice(ApiModel):
    """CashshopNoticeListCashshopNotice"""
    title: str | None = None  # 공지 제목
    url: str | None = None  # 공지 링크
    notice_id: int | None = None  # 공지 식별자
    date: str | None = None  # 공지 등록일(시) (KST)
    date_sale_start: str | None = None  # 판매 시작일(시) (KST)
    date_sale_end: str | None = None  # 판매 종료일(시) (KST)
    ongoing_flag: str | None = None  # 상시 판매 여부 (true - 상시)


@dataclass(kw_only=True)
class CashshopNoticeDetail(ApiModel):
    """캐시샵 공지 상세 조회 응답 (/maplestory/v1/notice-cashshop/detail)"""
    title: str | None = None  # 공지 제목
    url: str | None = None  # 공지 링크
    contents: str | None = None  # 공지 본문
    date: str | None = None  # 공지 등록일(시) (KST)
    date_sale_start: str | None = None  # 판매 시작일(시) (KST)
    date_sale_end: str | None = None  # 판매 종료일(시) (KST)
    ongoing_flag: str | None = None  # 상시 판매 여부 (true - 상시)
