# 임포트
import logging
import time
from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)


# 배치 작업
def run_daily_batch() -> None:
    """매일 실행할 배치 작업"""
    logging.info("일일 배치 시작: %s", datetime.now().isoformat())
    # 여기에 실제 작업(DB 집계, 리포트 생성, 메일 발송 등) 연결
    time.sleep(1)
    logging.info("일일 배치 완료")


def run_interval_batch() -> None:
    """주기적으로 실행할 배치 작업"""
    logging.info("헬스체크/큐 처리 배치 실행")


def main() -> None:
    scheduler = BackgroundScheduler(timezone="Asia/Seoul")

    # 1) 매일 오전 9시 실행
    scheduler.add_job(
        run_daily_batch,
        trigger=CronTrigger(hour=9, minute=0),
        id="daily_batch",
        max_instances=1,       # 이전 작업이 안 끝났으면 중복 실행 방지
        coalesce=True,         # 밀린 실행은 1번만 합쳐서 실행
        replace_existing=True,
    )

    # 2) 5분마다 실행
    scheduler.add_job(
        run_interval_batch,
        trigger="interval",
        minutes=5,
        id="interval_batch",
        max_instances=1,
        replace_existing=True,
    )

    scheduler.start()
    logging.info("배치 스케줄러 시작됨 (종료: Ctrl+C)")

    try:
        while True:
            time.sleep(1)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown(wait=True)
        logging.info("배치 스케줄러 종료됨")


if __name__ == "__main__":
    main()