import random
import uuid
import requests
import time
from rich.console import Console
from rich.prompt import Prompt, IntPrompt
from rich.progress import track
import pyfiglet

def start_proxy_attack():
    sources = [
        "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=1000&country=all&ssl=all&anonymity=all",
        "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt",
        "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/http.txt",
        "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt"
    ]

    user_agents = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
        "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:89.0)",
        "Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X)",
        "Mozilla/5.0 (Linux; Android 10; SM-G973F)"
    ]

    proxies = set()
    for url in sources:
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                lines = response.text.strip().splitlines()
                proxies.update(lines)
        except Exception as e:
            print(f"Error loading from {url}: {e}")


console = Console()

RANDOM_MESSAGES = [
        "เงี่ยนพ่อมึงอะ",
        "จับยัดนะควย",
        "ลงสอตรี่หาพ่อมึงเถอะ",
        "พ่อเเม่พี่ตายยัง",
        "กู  nektri ",
        "พ่อมึงต่ายลูกอีเหี้ย",
        "ไปต่ายเถอะ",
        "หี",
        "ลูกหมา",
        "ลุกเม่ต่าย",
        "กูNEKTRI",
        "มาดิสัส",
        "อย่าเก่งเเต่ปาก",
        "มึงโดนเเล้ว",
        "บักควย",
        "ลุกอีสัส",
        "สันด้านหมา",
        "มึงไม่ดีเอง",
        "เกิดมาหาพ่อมึงอะ",
        "อีสานจัด",
        "มาดิจะ",
        "นัดตีป่าว",
        "ออกมากูรอละ",
        "ใจกากจัด",
        "ว้าวๆๆๆบูห",
        "เข้ามาดิ",
        "ไปต่าย",
        "สาธุ1111",
        "ลูกกาก",
        "ปากเเตก",
        "น่าโดนสนตีน",
        "หมดหี",
        "ขายหีหรอหรือหำ",
        "รั่วไหม",
        "หนูเงี่ยนอะเสี่ย",
        "ช่วยเย็ดหน่อย",
        "เป็นเเฟนเเม่มึงได้ไหม",
        "ควย",
        "สัส",
        "ปัญญาอ่อนจัด",
        "มา",
        "ทำไรห",
        "กูสั่งงาน",
        "กลับมาละ",
        "เเลกหใัเไหใ",
        "เขียนหร",
        "กกนห",
        "ขอเย็ดเเม่มึฃ",
        "หำเข็ฃ",
        "เเตกในปะ",
        "ควยเเข็งจริงนะ",
        "ไม่ไหวเเตกละ",
        'เอารูปเเม่มึงมาเเตกในละ',
        "เสี่ยงมาก",
        "ไปไหน",
        "ไปพ่องไหม",
        "พ่อมึงไปไหน",
        "ลูกอีปอบ",
        "พ่อมึงสั่งสอนปะ",
        "รั่วหี"

  ]

def random_device_id():
    return str(uuid.uuid4())

def send_ngl(username, message, amount, is_random):
    url = "https://ngl.link/api/submit"
    headers = {"User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X)"}

    sent, fail = 0, 0
    start = time.time()

    for _ in track(range(amount), description="[cyan]🚀 กำลังสเเปม...."):
        try:
            text = message if not is_random else random.choice(RANDOM_MESSAGES)
            payload = {
                "username": username,
                "question": text,
                "deviceId": random_device_id()
            }
            res = requests.post(url, json=payload, headers=headers)
            if res.status_code == 200:
                sent += 1
            else:
                fail += 1
        except:
            fail += 1

    end = time.time()
    duration = round(end - start, 2)
    console.print(f"\n[green]✅ ส่งสำเร็จ:[/green] {sent}")
    console.print(f"[red]❌ ล้มเหลว:[/red] {fail}")
    console.print(f"[yellow]⏱ เวลา:[/yellow] {duration} วินาที")

def main():
    ascii_banner = pyfiglet.figlet_format("Nektri NGL")
    console.print(f"[cyan]{ascii_banner}[/cyan]")

    console.print("[bold cyan]📌 เลือกรูปแบบ[/bold cyan]")
    console.print("1. กำหนดข้อความเอง")
    console.print("2. สุ่มข้อความด่า")

    choice = Prompt.ask("เลือก [1/2]", choices=["1", "2"])
    username = Prompt.ask("👤 กรอกชื่อผู้ใช้ NGL")
    message = ""

    if choice == "1":
        message = Prompt.ask("💬 กรอกข้อความ")

    amount = IntPrompt.ask("จำนวน สูงสุด100ครับ", default=10)
    amount = min(amount, 100)

    send_ngl(username, message, amount, is_random=(choice == "2"))

if __name__ == "__main__":
    main()
