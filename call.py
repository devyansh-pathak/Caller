import subprocess 
import time

def make_call(number):
    number = int(number)
    number = str(number)
    if len(number)==10:
        result = subprocess.run(
            [
                "adb","shell","am","start",
                "-a","android.intent.action.CALL",
                "-d",f"tel:+91{int(number)}"
            ],
            capture_output=True,text=True,timeout=10
        )
    return result.returncode == 0, result.stderr

def msg(number):
    number = int(number)
    number = str(number)
    if len(number)==10:
        subprocess.run(
            [
                "adb","shell","am","start","-a",
                "android.intent.action.VIEW","-d",
                f"https://wa.me/91{int(number)}?text=Hello"
            ])
        time.sleep(2)   

        subprocess.run([
            "adb", "shell", "input", "tap", "646", "1470"
            ])
        return True, None
        