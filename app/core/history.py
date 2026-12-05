"""إدارة قاعدة بيانات SQLite للتاريخ والطابور والبيانات الوصفية."""

from __future__ import annotations

import json
import sqlite3
import threading
from pathlib import Path
from typing import Optional

from app.models.download_task import DownloadTask, TaskState
from app.utils.paths import database_path
from app.utils.timeutil import utcnow


class HistoryDB:
    """واجهة قاعدة بيانات SQLite مع دعم الخيوط المتعددة."""

    def __init__(self, db_path: Optional[Path] = None) -> None:
        self.db_path = db_path or database_path()
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        self._closed = False
        self._conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA journal_mode=WAL")
        self._conn.execute("PRAGMA foreign_keys=ON")
        self._init_schema()

    def _init_schema(self) -> None:
        """إنشاء الجداول إن لم تكن موجودة."""

        with self._lock:
            self._conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS history (
                    id            TEXT PRIMARY KEY,
                    url           TEXT NOT NULL,
                    title         TEXT NOT NULL,
                    platform      TEXT NOT NULL,
                    kind          TEXT NOT NULL,
                    quality       TEXT,
                    container     TEXT,
                    file_path     TEXT,
                    file_size     INTEGER,
                    duration      INTEGER,
                    thumbnail_url TEXT,
                    completed_at  TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_history_title
                    ON history(title COLLATE NOCASE);
                CREATE INDEX IF NOT EXISTS idx_history_platform
                    ON history(platform);
                CREATE INDEX IF NOT EXISTS idx_history_date
                    ON history(completed_at DESC);

                CREATE TABLE IF NOT EXISTS queue (
                    id          TEXT PRIMARY KEY,
                    payload     TEXT NOT NULL,
                    state       TEXT NOT NULL,
                    position    INTEGER NOT NULL,
                    retry_count INTEGER NOT NULL DEFAULT 0,
                    created_at  TEXT NOT NULL,
                    updated_at  TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_queue_state_pos
                    ON queue(state, position);

                CREATE TABLE IF NOT EXISTS meta (
                    key   TEXT PRIMARY KEY,
                    value TEXT
                );
                """
            )
            self._conn.commit()

    # ------------------------------------------------------------------
    #Queue operations
    # ------------------------------------------------------------------
    def add_to_queue(self, task: DownloadTask, position: int) -> None:
        """إضافة مهمة إلى طابور الانتظار."""

        payload = json.dumps(task.to_dict(), ensure_ascii=False)
        with self._lock:
            self._conn.execute(
                """
                INSERT OR REPLACE INTO queue
                (id, payload, state, position, retry_count, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    task.id,
                    payload,
                    task.state.value,
                    position,
                    task.retry_count,
                    task.created_at.isoformat(),
                    task.updated_at.isoformat(),
                ),
            )
            self._conn.commit()

    def get_queue(self) -> list[DownloadTask]:
        """جلب جميع المهام في الطابور مرتبة حسب الموقع."""

        with self._lock:
            rows = self._conn.execute(
                "SELECT payload FROM queue ORDER BY position ASC"
            ).fetchall()
        return [DownloadTask.from_dict(json.loads(r["payload"])) for r in rows]

    def get_task(self, task_id: str) -> Optional[DownloadTask]:
        """جلب مهمة معينة من الطابور."""

        with self._lock:
            row = self._conn.execute(
                "SELECT payload FROM queue WHERE id = ?", (task_id,)
            ).fetchone()
        if row is None:
            return None
        return DownloadTask.from_dict(json.loads(row["payload"]))

    def update_task_state(self, task_id: str, state: TaskState, **fields) -> None:
        """تحديث حالة المهمة ومجالات إضافية في الطابور."""

        with self._lock:
            payload_row = self._conn.execute(
                "SELECT payload FROM queue WHERE id = ?", (task_id,)
            ).fetchone()
            if payload_row is None:
                return
            task = DownloadTask.from_dict(json.loads(payload_row["payload"]))
            task.state = state
            task.updated_at = utcnow()
            for key, value in fields.items():
                if hasattr(task, key):
                    setattr(task, key, value)

            payload = json.dumps(task.to_dict(), ensure_ascii=False)
            self._conn.execute(
                """
                UPDATE queue
                SET payload = ?, state = ?, retry_count = ?, updated_at = ?
                WHERE id = ?
                """,
                (
                    payload,
                    task.state.value,
                    task.retry_count,
                    task.updated_at.isoformat(),
                    task_id,
                ),
            )
            self._conn.commit()

    def increment_retry(self, task_id: str) -> None:
        """زيادة عداد إعادة المحاولة."""

        with self._lock:
            self._conn.execute(
                "UPDATE queue SET retry_count = retry_count + 1 WHERE id = ?",
                (task_id,),
            )
            self._conn.commit()

    def remove_from_queue(self, task_id: str) -> None:
        """حذف مهمة من الطابور."""

        with self._lock:
            self._conn.execute("DELETE FROM queue WHERE id = ?", (task_id,))
            self._conn.commit()

    def clear_completed(self) -> int:
        """مسح المهام المكتملة من الطابور (يبقى السجل كما هو)."""

        with self._lock:
            cursor = self._conn.execute(
                "DELETE FROM queue WHERE state = ?", (TaskState.COMPLETED.value,)
            )
            self._conn.commit()
            return cursor.rowcount

    # ------------------------------------------------------------------
    # History operations
    # ------------------------------------------------------------------
    def add_to_history(self, task: DownloadTask) -> None:
        """نقل مهمة مكتملة من الطابور إلى السجل داخل معاملة واحدة."""

        now = utcnow().isoformat()
        with self._lock:
            self._conn.execute(
                """
                INSERT OR REPLACE INTO history
                (id, url, title, platform, kind, quality, container,
                 file_path, file_size, duration, thumbnail_url, completed_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    task.id,
                    task.url,
                    task.title,
                    task.platform,
                    task.kind.value,
                    task.quality,
                    task.container,
                    task.output_path,
                    task.downloaded_bytes,
                    None,  # duration
                    task.thumbnail_url,
                    now,
                ),
            )
            self._conn.execute("DELETE FROM queue WHERE id = ?", (task.id,))
            self._conn.commit()

    def search_history(
        self,
        query: str = "",
        platform: str = "",
        limit: int = 100,
        offset: int = 0,
    ) -> list[dict]:
        """البحث في سجل التحميلات."""

        sql = "SELECT * FROM history WHERE 1=1"
        params: list = []

        if query:
            sql += " AND (title LIKE ? OR platform LIKE ? OR url LIKE ?)"
            like = f"%{query}%"
            params.extend([like, like, like])
        if platform:
            sql += " AND platform = ?"
            params.append(platform)

        sql += " ORDER BY completed_at DESC LIMIT ? OFFSET ?"
        params.extend([limit, offset])

        with self._lock:
            rows = self._conn.execute(sql, params).fetchall()
        return [dict(r) for r in rows]

    def delete_from_history(self, task_id: str) -> bool:
        """حذف سجل محدد."""

        with self._lock:
            cursor = self._conn.execute("DELETE FROM history WHERE id = ?", (task_id,))
            self._conn.commit()
            return cursor.rowcount > 0

    def clear_history(self) -> int:
        """مسح كامل السجل."""

        with self._lock:
            cursor = self._conn.execute("DELETE FROM history")
            self._conn.commit()
            return cursor.rowcount

    # ------------------------------------------------------------------
    # Meta / schema version
    # ------------------------------------------------------------------
    def get_meta(self, key: str) -> Optional[str]:
        with self._lock:
            row = self._conn.execute(
                "SELECT value FROM meta WHERE key = ?", (key,)
            ).fetchone()
        return row["value"] if row else None

    def set_meta(self, key: str, value: str) -> None:
        with self._lock:
            self._conn.execute(
                "INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)",
                (key, value),
            )
            self._conn.commit()

    def reset_in_progress_tasks(self) -> list[DownloadTask]:
        """إعادة المهام التي كانت جارية وقت الإغلاق إلى QUEUED (استعادة بعد انهيار)."""

        in_progress = [
            TaskState.DOWNLOADING,
            TaskState.ANALYZING,
            TaskState.PROCESSING,
        ]
        placeholders = ",".join("?" for _ in in_progress)
        restored: list[DownloadTask] = []
        with self._lock:
            rows = self._conn.execute(
                f"SELECT payload FROM queue WHERE state IN ({placeholders})",
                tuple(s.value for s in in_progress),
            ).fetchall()
            for row in rows:
                task = DownloadTask.from_dict(json.loads(row["payload"]))
                task.state = TaskState.QUEUED
                task.speed = 0.0
                task.updated_at = utcnow()
                payload = json.dumps(task.to_dict(), ensure_ascii=False)
                self._conn.execute(
                    "UPDATE queue SET payload = ?, state = ?, updated_at = ? WHERE id = ?",
                    (
                        payload,
                        TaskState.QUEUED.value,
                        task.updated_at.isoformat(),
                        task.id,
                    ),
                )
                restored.append(task)
            self._conn.commit()
        return restored

    def close(self) -> None:
        if self._closed:
            return
        self._closed = True
        with self._lock:
            self._conn.close()
