import win32serviceutil
import win32service
import win32event
import servicemanager
import os

RESTART_FILE = os.path.join(
    os.environ.get("ProgramData", r"C:\ProgramData"),
    "AllTheRobux3",
    "restart_count.txt"
)


def after_two_restarts():
    #put the funny shit here :)
    pass


def get_restart_count():
    os.makedirs(os.path.dirname(RESTART_FILE), exist_ok=True)

    try:
        with open(RESTART_FILE, "r") as f:
            return int(f.read())
    except (FileNotFoundError, ValueError):
        return 0


def set_restart_count(count):
    with open(RESTART_FILE, "w") as f:
        f.write(str(count))


class AllTheRobuxService(win32serviceutil.ServiceFramework):
    _svc_name_ = "AllTheRobux3"
    _svc_display_name_ = "AllTheRobux3 Service"
    _svc_description_ = "AllTheRobux3 background service."

    def __init__(self, args):
        super().__init__(args)
        self.stop_event = win32event.CreateEvent(
            None, 0, 0, None
        )

    def SvcStop(self):
        self.ReportServiceStatus(
            win32service.SERVICE_STOP_PENDING
        )
        win32event.SetEvent(self.stop_event)

    def SvcDoRun(self):
        count = get_restart_count() + 1
        set_restart_count(count)

        servicemanager.LogInfoMsg(
            f"AllTheRobux3 started. Start count: {count}"
        )

        if count == 3:
            after_two_restarts()

        win32event.WaitForSingleObject(
            self.stop_event,
            win32event.INFINITE
        )


if __name__ == "__main__":
    win32serviceutil.HandleCommandLine(
        AllTheRobuxService
    )