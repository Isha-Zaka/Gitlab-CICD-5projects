from datetime import datetime

def pipeline_run():
    now = datetime.now()
    print("GitLab CI/CD Pipeline Test")
    print("Run Time:", now.strftime("%Y-%m-%d %H:%M:%S"))


if __name__ == "__main__":
    pipeline_run()
