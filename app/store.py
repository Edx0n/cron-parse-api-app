from app.schemas.cron import CronExpression

DB = {
    "1": CronExpression(id="1", name="Daily Backup", expression="0 0 * * *", description="Runs daily at midnight"),
    "2": CronExpression(id="2", name="Cleanup", expression="0 2 * * 0", description="Weekly cleanup on Sunday"),
    "3": CronExpression(id="3", name="Health Check", expression="*/5 * * * *", description="Every 5 minutes")
}