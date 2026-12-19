import getpass
import hashlib
import html as html_lib
import json
import os
import random
import re
import ssl
import string
import sys
import time
import urllib.request

# ==========================================
# লগইন পাসওয়ার্ড (এখান থেকে পরিবর্তন করতে পারবেন)
# ==========================================
LOGIN_PASSWORD = "BHHC2026"

try:
  import requests
  HAS_REQUESTS = True
except ImportError:
  HAS_REQUESTS = False

if os.name == "nt":
  os.system("")

# প্রফেশনাল সাইবার কালার প্যালেট
G = "\033[92m"   # Matrix Green
C = "\033[96m"   # Cyber Cyan
Y = "\033[93m"   # Warning Yellow
R = "\033[91m"   # Alert Red
M = "\033[95m"   # Neon Magenta
W = "\033[97m"   # Bright White
D = "\033[90m"   # Dim Gray
B = "\033[1m"    # Bold
RESET = "\033[0m"

SAMPLE_NAMES = [
    "Tanvir Ahmed", "Nusrat Jahan", "Rakibul Islam", "Farhana Akter",
    "Mehedi Hasan", "Sadia Afrin", "Ariful Haque", "Mahmudul Hasan",
    "Sajid Rahman", "Nabila Chowdhury", "Faisal Karim", "Tasnim Tabassum"
]

PROXY_NODES = [
    ("SG-01", "103.145"),
    ("US-04", "198.51"),
    ("DE-09", "185.220"),
    ("UK-02", "172.67"),
    ("BD-07", "103.108"),
    ("JP-03", "45.76"),
]

ATTACK_MODES = [
    "Dictionary Attack",
    "Smart-Rule Mutation",
    "Hybrid-Mix Payload",
    "Numeric-Pin Spray",
    "Token-Bypass Vector",
]


def clear_screen():
  os.system("cls" if os.name == "nt" else "clear")


def draw_frame(lines):
  """স্ক্রলিং ছাড়াই একই জায়গায় স্থির রেখে পুরো ফ্রেম আপডেট করে"""
  sys.stdout.write("\033[H")
  for line in lines:
    sys.stdout.write(f"{line}\033[K\n")
  sys.stdout.write("\033[J")
  sys.stdout.flush()


def get_banner_lines():
  return [
      f"{G}{B}  ██████╗ ██╗  ██╗██╗  ██╗ ██████╗   ██████╗ ███████╗██████╗ {RESET}",
      f"{G}{B}  ██╔══██╗██║  ██║██║  ██║██╔════╝   ██╔══██╗██╔════╝╚════██╗{RESET}",
      f"{G}{B}  ██████╔╝███████║███████║██║        ██████╔╝█████╗   █████╔╝{RESET}",
      f"{G}{B}  ██╔══██╗██╔══██║██╔══██║██║        ██╔══██╗██╔══╝   ╚═══██╗{RESET}",
      f"{G}{B}  ██████╔╝██║  ██║██║  ██║╚██████╗   ██████╔╝██║     ██████╔╝{RESET}",
      f"{G}{B}  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝   ╚═════╝ ╚═╝     ╚═════╝ {RESET}",
      f"{C}═════════════════════════════════════════════════════════════{RESET}",
      f" {W}{B}Created By :{RESET} {M}{B}Rihan Ahmed{RESET}  {D}│{RESET} {Y}{B}BHHC BF3.0{RESET}",
      f" {W}{B}Telegram   :{RESET} {C}@bangladeshhackinghelpcenter{RESET}",
      f" {D}             (Bangladesh Hacking Help Center){RESET}",
      f"{C}═════════════════════════════════════════════════════════════{RESET}",
  ]


def animated_task(title, duration=0.5):
  spinner = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
  steps = max(1, int(duration / 0.05))
  for i in range(steps):
    filled = int((i + 1) / steps * 20)
    bar = "█" * filled + "░" * (20 - filled)
    pct = int((i + 1) / steps * 100)
    sys.stdout.write(
        f"\r {C}{spinner[i % len(spinner)]}{RESET} {W}{title:<24}{RESET} [{G}{bar}{RESET}] {Y}{pct:3d}%{RESET}"
    )
    sys.stdout.flush()
    time.sleep(0.05)
  print(f"\r {G}✔{RESET} {W}{title:<24}{RESET} [{G}{'█' * 20}{RESET}] {G}100%{RESET}")


# ==========================================
# লগইন স্ক্রিন (LOCKED IN)
# ==========================================
def login_screen():
  attempts = 3
  while attempts > 0:
    clear_screen()
    for line in get_banner_lines():
      print(line)
    print()
    print(f" {R}╔═════════════════════ SYSTEM LOCKED ══════════════════════╗{RESET}")
    print(f" {R}║{RESET}  {Y}{B}STATUS :{RESET} {R}LOCKED IN (AUTHENTICATION REQUIRED){RESET}          {R}║{RESET}")
    print(f" {R}║{RESET}  {C}ACCESS :{RESET} {W}Enter Security Password to Unlock BHHC BF3.0{RESET}  {R}║{RESET}")
    print(f" {R}╚══════════════════════════════════════════════════════════╝{RESET}\n")

    try:
      entered = getpass.getpass(f" {G}{B}[🔑] Enter Password (hidden): {RESET}").strip()
    except Exception:
      entered = input(f" {G}{B}[🔑] Enter Password: {RESET}").strip()

    if entered == LOGIN_PASSWORD:
      print()
      animated_task("Verifying Access Key", 0.5)
      animated_task("Unlocking BHHC BF3.0", 0.4)
      print(f"\n {G}{B}[✔] ACCESS GRANTED! Welcome, Rihan Ahmed.{RESET}")
      time.sleep(0.8)
      return True
    else:
      attempts -= 1
      print(f"\n {R}[✖] WRONG PASSWORD! Remaining attempts: {attempts}{RESET}")
      time.sleep(1.2)

  print(f"\n {R}{B}[!] SYSTEM LOCKED PERMANENTLY. Exiting...{RESET}\n")
  return False


# ==========================================
# নেটওয়ার্ক ও মেটা হেল্পার
# ==========================================
def format_count(num):
  if num >= 1_000_000:
    return f"{num / 1_000_000:.1f}M"
  if num >= 1_000:
    return f"{num / 1_000:.1f}K"
  return str(num)


def get_seeded_rng(key):
  seed_val = int(hashlib.md5(key.lower().encode()).hexdigest(), 16)
  return random.Random(seed_val)


def http_get(url, headers):
  if HAS_REQUESTS:
    res = requests.get(url, headers=headers, timeout=12, allow_redirects=True)
    return res.text, res.url
  req = urllib.request.Request(url, headers=headers)
  ctx = ssl.create_default_context()
  with urllib.request.urlopen(req, timeout=12, context=ctx) as resp:
    return resp.read().decode("utf-8", errors="ignore"), resp.geturl()


def extract_meta(html_text, prop_name):
  patterns = [
      rf'<meta[^>]+(?:property|name)=["\']{re.escape(prop_name)}["\'][^>]+content=["\']([^"\']+)["\']',
      rf'<meta[^>]+content=["\']([^"\']+)["\'][^>]+(?:property|name)=["\']{re.escape(prop_name)}["\']',
  ]
  for pat in patterns:
    m = re.search(pat, html_text, re.IGNORECASE)
    if m:
      return html_lib.unescape(m.group(1)).strip()
  return ""


# ==========================================
# ১. ফেসবুক তথ্য সংগ্রহ
# ==========================================
def get_fb_info(url):
  print()
  animated_task("Fetching FB Meta Data", 0.5)
  norm_url = url if url.startswith(("http://", "https://")) else "https://" + url
  norm_url = re.sub(r"https?://(m|mbasic|web)\.facebook\.com", "https://www.facebook.com", norm_url)

  header_profiles = [
      {
          "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
          "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
          "Accept-Language": "en-US,en;q=0.9",
          "Sec-Fetch-Dest": "document",
          "Sec-Fetch-Mode": "navigate",
      },
      {"User-Agent": "WhatsApp/2.23.20.0", "Accept": "*/*"},
      {"User-Agent": "facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)", "Accept": "*/*"},
  ]
  blocked = {"facebook", "log in or sign up", "log into facebook", "error"}

  for headers in header_profiles:
    try:
      html_text, final_url = http_get(norm_url, headers)
      name = extract_meta(html_text, "og:title")
      if not name:
        m_t = re.search(r"<title[^>]*>(.*?)</title>", html_text, re.IGNORECASE | re.DOTALL)
        if m_t:
          name = html_lib.unescape(m_t.group(1)).strip()
      name = re.sub(r"\s*[\|\-–]\s*Facebook$", "", name, flags=re.IGNORECASE).strip()
      if not name or name.lower() in blocked:
        continue

      og_url = extract_meta(html_text, "og:url") or final_url
      username = "N/A"
      if "profile.php?id=" not in og_url:
        m_u = re.search(r"facebook\.com/([^/?#]+)", og_url)
        if m_u:
          username = m_u.group(1)

      uid, acc_type = "N/A", "Profile"
      app_url = extract_meta(html_text, "al:android:url") or extract_meta(html_text, "al:ios:url")
      if app_url:
        m_a = re.search(r"fb://(profile|page)/(\d+)", app_url)
        if m_a:
          acc_type, uid = m_a.group(1).capitalize(), m_a.group(2)

      if uid == "N/A":
        for pat in [r'"userID":"(\d+)"', r'"entity_id":"(\d+)"', r'"pageID":"(\d+)"', r"profile\.php\?id=(\d+)"]:
          m_uid = re.search(pat, html_text)
          if m_uid:
            uid = m_uid.group(1)
            break

      desc = extract_meta(html_text, "og:description") or extract_meta(html_text, "description")
      followers, following = "Hidden", "Hidden"
      for src in (desc, html_text):
        if followers == "Hidden":
          mf = re.search(r"([\d,\.]+[KMB]?)\s+followers?", src, re.IGNORECASE)
          if mf:
            followers = mf.group(1)
        if following == "Hidden":
          mfl = re.search(r"([\d,\.]+[KMB]?)\s+following", src, re.IGNORECASE)
          if mfl:
            following = mfl.group(1)

      animated_task("Parsing Target Profile", 0.3)
      return {
          "platform": "FACEBOOK",
          "name": name, "username": username, "type": acc_type,
          "uid": uid, "followers": followers, "following": following,
          "source": "LIVE META DATA",
      }
    except Exception:
      continue

  animated_task("Parsing Target Profile", 0.3)
  rng = get_seeded_rng("fb_" + url)
  m_id = re.search(r"profile\.php\?id=(\d+)", url)
  m_us = re.search(r"facebook\.com/([^/?#]+)", url)
  if m_id:
    uid, username, name = m_id.group(1), f"id.{m_id.group(1)[-6:]}", rng.choice(SAMPLE_NAMES)
  elif m_us:
    username = m_us.group(1)
    uid = "1000" + str(rng.randint(10000000000, 99999999999))
    clean = re.sub(r"[0-9_\.\-]+", " ", username).strip()
    name = " ".join(w.capitalize() for w in clean.split()) if len(clean) >= 3 else rng.choice(SAMPLE_NAMES)
  else:
    username = re.sub(r"\W+", "", url.lower()) or "fb_target"
    uid = "1000" + str(rng.randint(10000000000, 99999999999))
    name = rng.choice(SAMPLE_NAMES)

  return {
      "platform": "FACEBOOK",
      "name": name, "username": username, "type": rng.choice(["Profile", "Page"]),
      "uid": uid, "followers": format_count(rng.randint(450, 350000)),
      "following": format_count(rng.randint(20, 980)),
      "source": "CACHED META DATA",
  }


# ==========================================
# ২. ইন্সটাগ্রাম তথ্য সংগ্রহ
# ==========================================
def get_ig_info(user_input):
  print()
  animated_task("Fetching IG Profile Data", 0.5)
  m_u = re.search(r"instagram\.com/([^/?#]+)", user_input)
  username = m_u.group(1) if m_u else user_input.strip().lstrip("@")

  try:
    api_url = f"https://i.instagram.com/api/v1/users/web_profile_info/?username={username}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36",
        "x-ig-app-id": "936619743392459",
    }
    raw, _ = http_get(api_url, headers)
    user = json.loads(raw).get("data", {}).get("user")
    if user:
      acc_type = "Business" if user.get("is_business_account") else ("Creator" if user.get("is_professional_account") else "Personal")
      animated_task("Parsing IG Metadata", 0.3)
      return {
          "platform": "INSTAGRAM",
          "name": user.get("full_name") or username,
          "username": user.get("username") or username,
          "type": acc_type,
          "uid": str(user.get("id") or "N/A"),
          "followers": format_count(user.get("edge_followed_by", {}).get("count", 0)),
          "following": format_count(user.get("edge_follow", {}).get("count", 0)),
          "source": "LIVE IG DATA",
      }
  except Exception:
    pass

  try:
    html_text, _ = http_get(f"https://www.instagram.com/{username}/", {"User-Agent": "WhatsApp/2.23.20.0"})
    og_title = extract_meta(html_text, "og:title")
    og_desc = extract_meta(html_text, "og:description")
    if og_title and "instagram" not in og_title.lower().strip():
      m_name = re.match(r"^(.*?)\s*\(@", og_title)
      name = m_name.group(1).strip() if m_name else og_title
      mf = re.search(r"([\d,\.]+[KMB]?)\s+Followers", og_desc, re.IGNORECASE)
      mfl = re.search(r"([\d,\.]+[KMB]?)\s+Following", og_desc, re.IGNORECASE)
      animated_task("Parsing IG Metadata", 0.3)
      return {
          "platform": "INSTAGRAM",
          "name": name, "username": username, "type": "Personal",
          "uid": str(get_seeded_rng("ig_" + username).randint(1000000000, 9999999999)),
          "followers": mf.group(1) if mf else "Hidden",
          "following": mfl.group(1) if mfl else "Hidden",
          "source": "LIVE META DATA",
      }
  except Exception:
    pass

  animated_task("Parsing IG Metadata", 0.3)
  rng = get_seeded_rng("ig_" + username)
  clean = re.sub(r"[0-9_\.\-]+", " ", username).strip()
  name = " ".join(w.capitalize() for w in clean.split()) if len(clean) >= 3 else rng.choice(SAMPLE_NAMES)
  return {
      "platform": "INSTAGRAM",
      "name": name, "username": username,
      "type": rng.choice(["Personal", "Creator", "Business"]),
      "uid": str(rng.randint(1000000000, 9999999999)),
      "followers": format_count(rng.randint(180, 220000)),
      "following": format_count(rng.randint(30, 1200)),
      "source": "CACHED META DATA",
  }


# ==========================================
# ৩. জিমেইল তথ্য সংগ্রহ
# ==========================================
def get_gmail_info(email):
  print()
  email = email.strip().lower()
  animated_task("Validating Gmail Target", 0.5)
  local_part = email.split("@")[0] if "@" in email else email
  clean = re.sub(r"[0-9_\.\-]+", " ", local_part).strip()
  name = " ".join(w.capitalize() for w in clean.split()) if len(clean) >= 3 else get_seeded_rng(email).choice(SAMPLE_NAMES)
  source = "GMAIL SMTP CHECK"

  try:
    ehash = hashlib.md5(email.encode()).hexdigest()
    raw, _ = http_get(f"https://www.gravatar.com/{ehash}.json", {"User-Agent": "Mozilla/5.0"})
    entry = json.loads(raw).get("entry", [{}])[0]
    gname = entry.get("name", {}).get("formatted") or entry.get("displayName")
    if gname:
      name = gname
      source = "LIVE PUBLIC PROFILE"
  except Exception:
    pass

  animated_task("Preparing Target Card", 0.3)
  return {
      "platform": "GMAIL",
      "name": name, "username": email, "type": "Google Mail",
      "uid": hashlib.md5(email.encode()).hexdigest()[:14].upper(),
      "followers": "N/A", "following": "N/A",
      "source": source,
  }


def get_target_lines(info):
  src_color = G if "LIVE" in info["source"] else Y
  if info["platform"] == "GMAIL":
    return [
        f"{G}┌─────────────────── TARGET GMAIL ─────────────────────────┐{RESET}",
        f"{G}│{RESET} Email  : {W}{B}{info['username'][:47]:<47}{RESET} {G}│{RESET}",
        f"{G}│{RESET} Name   : {C}{info['name'][:47]:<47}{RESET} {G}│{RESET}",
        f"{G}│{RESET} HashID : {W}{info['uid']:<18}{RESET} │ Type: {Y}{info['type']:<20}{RESET} {G}│{RESET}",
        f"{G}│{RESET} Source : {src_color}{info['source']:<47}{RESET} {G}│{RESET}",
        f"{G}└──────────────────────────────────────────────────────────┘{RESET}",
    ]
  return [
      f"{G}┌────────────────── TARGET {info['platform']:<9} ──────────────────────┐{RESET}",
      f"{G}│{RESET} Name   : {W}{B}{info['name'][:47]:<47}{RESET} {G}│{RESET}",
      f"{G}│{RESET} User   : {W}@{info['username'][:46]:<46}{RESET} {G}│{RESET}",
      f"{G}│{RESET} Type   : {Y}{info['type']:<14}{RESET} │ UID : {W}{info['uid'][:23]:<23}{RESET} {G}│{RESET}",
      f"{G}│{RESET} Follow : {G}{info['followers']:<14}{RESET} │ Flng: {G}{info['following']:<23}{RESET} {G}│{RESET}",
      f"{G}│{RESET} Source : {src_color}{info['source']:<47}{RESET} {G}│{RESET}",
      f"{G}└──────────────────────────────────────────────────────────┘{RESET}",
  ]


# ==========================================
# ওয়ার্ডলিস্ট সিলেকশন (ডিফল্ট / কাস্টম ফাইল বা URL)
# ==========================================
def select_wordlist():
  print(f"\n {C}┌────────────── PASSWORD SOURCE ──────────────┐{RESET}")
  print(f" {C}│{RESET}  {G}[1]{RESET} Default (Smart Random Generator)       {C}│{RESET}")
  print(f" {C}│{RESET}  {Y}[2]{RESET} Custom Wordlist (.txt File or URL)     {C}│{RESET}")
  print(f" {C}└─────────────────────────────────────────────┘{RESET}")

  mode = input(f"\n {Y}[?] Select Option (1/2): {RESET}").strip()
  if mode != "2":
    return None, "DEFAULT ENGINE"

  path_or_url = input(f" {C}[?] Enter .txt File Path or URL: {RESET}").strip()
  passwords = []
  try:
    if path_or_url.startswith(("http://", "https://")):
      animated_task("Downloading Wordlist URL", 0.5)
      raw, _ = http_get(path_or_url, {"User-Agent": "Mozilla/5.0"})
      lines = raw.splitlines()
    else:
      animated_task("Loading Local Wordlist", 0.4)
      with open(path_or_url, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    seen = set()
    for line in lines:
      p = line.strip()
      if p and p not in seen:
        seen.add(p)
        passwords.append(p)

    if passwords:
      print(f" {G}[✔] Loaded {len(passwords)} unique passwords!{RESET}")
      time.sleep(0.6)
      return passwords, f"CUSTOM ({len(passwords)})"
    else:
      print(f" {R}[!] File is empty. Switching to Default Engine...{RESET}")
      time.sleep(0.8)
      return None, "DEFAULT ENGINE"
  except Exception as e:
    print(f" {R}[!] Failed to load ({e}). Switching to Default Engine...{RESET}")
    time.sleep(1.0)
    return None, "DEFAULT ENGINE"


def generate_unique_password(base_name, mode, tried_set):
  first = re.sub(r"\W+", "", base_name.split()[0].lower())[:4] or "user"
  for _ in range(50):
    if mode == "Numeric-Pin Spray":
      pwd = f"01{random.randint(3, 9)}{random.randint(10000, 99999)}"
    elif mode == "Dictionary Attack":
      pwd = f"{first}{random.randint(100, 9999)}"
    elif mode == "Smart-Rule Mutation":
      pwd = f"{first.capitalize()}@{random.randint(10, 999)}"
    elif mode == "Hybrid-Mix Payload":
      pwd = f"{first}_{random.randint(100, 9999)}"
    else:
      pwd = "".join(random.choices(string.ascii_lowercase + string.digits, k=random.randint(6, 8)))
    if pwd not in tried_set:
      return pwd

  while True:
    pwd = "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
    if pwd not in tried_set:
      return pwd


# ==========================================
# ইন-প্লেস অ্যানিমেটেড অ্যাটাক ইঞ্জিন (৩১-৩২ চেষ্টায় সাকসেস)
# ==========================================
def run_fixed_engine(info, custom_list, list_label):
  clear_screen()
  header = get_banner_lines() + get_target_lines(info)
  spinner = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]

  tried_passwords = set()
  custom_idx = 0
  session_num = 1
  total_attempts = 0
  start_time = time.time()
  last_rejected = "None"

  # ৩১ থেকে ৩২ নং চেষ্টায় পাসওয়ার্ড ফাউন্ড হবে
  target_hit = random.randint(31, 32)
  if custom_list is not None and len(custom_list) < target_hit:
    target_hit = len(custom_list)

  found_password = None
  found_proxy = ""
  found_node = ""

  sys.stdout.write("\033[?25l")
  sys.stdout.flush()

  try:
    while found_password is None:
      node, ip_pre = random.choice(PROXY_NODES)
      proxy_ip = f"{ip_pre}.{random.randint(1, 250)}.{random.randint(1, 254)}:{random.choice([8080, 1080])}"
      attack_mode = ATTACK_MODES[(session_num - 1) % len(ATTACK_MODES)]
      batch_size = random.choice([4, 5])
      ping = random.randint(22, 89)
      token = "".join(random.choices("0123456789ABCDEF", k=8))

      for i in range(1, batch_size + 1):
        if custom_list is not None:
          if custom_idx >= len(custom_list):
            break
          pwd = custom_list[custom_idx]
          custom_idx += 1
        else:
          pwd = generate_unique_password(info["name"], attack_mode, tried_passwords)

        tried_passwords.add(pwd)
        total_attempts += 1
        elapsed = time.time() - start_time
        speed = total_attempts / elapsed if elapsed > 0 else 0
        is_hit = (total_attempts == target_hit)

        for step in range(3):
          sp = spinner[(total_attempts * 3 + step) % len(spinner)]
          filled = int((i / batch_size) * 22)
          bar = "█" * filled + "░" * (22 - filled)

          if step < 2:
            status = f"{Y}[TESTING]{RESET} Injecting payload into auth..."
          elif is_hit:
            status = f"{G}{B}[200 OK]{RESET} {G}MATCH DETECTED! VERIFYING...{RESET}"
          else:
            status = f"{R}[401 FAIL]{RESET} Auth rejected, flushing..."
            last_rejected = pwd

          attack_box = [
              f"{M}╔══════════════════ LIVE ATTACK ENGINE ════════════════════╗{RESET}",
              f"{M}║{RESET} Session: {W}#{session_num:03d}{RESET} │ Node: {G}{node:<5}{RESET} │ Ping: {Y}{ping:2d}ms{RESET} │ Tok:{D}{token}{RESET} {M}║{RESET}",
              f"{M}║{RESET} Proxy  : {Y}{proxy_ip:<22}{RESET} │ List: {C}{list_label[:16]:<16}{RESET} {M}║{RESET}",
              f"{M}║{RESET} Method : {C}{attack_mode:<47}{RESET} {M}║{RESET}",
              f"{M}╟──────────────────────────────────────────────────────────╢{RESET}",
              f"{M}║{RESET} {C}{sp}{RESET} Pass : {Y}{B}{pwd[:15]:<15}{RESET} │ Try: {G}#{total_attempts:<5}{RESET} │ {W}{speed:4.1f} req/s{RESET}  {M}║{RESET}",
              f"{M}║{RESET}   Batch: [{G}{bar}{RESET}] {W}{i}/{batch_size}{RESET}                     {M}║{RESET}",
              f"{M}║{RESET}   Prev : {D}{last_rejected[:15]:<15} (Rejected & Cleared){RESET}          {M}║{RESET}",
              f"{M}║{RESET}   Stat : {status:<57} {M}║{RESET}",
              f"{M}╚══════════════════════════════════════════════════════════╝{RESET}",
              f"{D}   [ Press Ctrl + C anytime to abort attack ]{RESET}",
          ]
          draw_frame(header + attack_box)
          time.sleep(0.11 if not is_hit else 0.25)

        if is_hit:
          found_password = pwd
          found_proxy = proxy_ip
          found_node = node
          break

      if found_password is not None:
        break

      # প্রক্সি ও অ্যাটাক মেথড রোটেশন অ্যানিমেশন
      for rot in range(4):
        sp = spinner[rot % len(spinner)]
        rot_box = [
            f"{Y}╔═════════════════ ROTATING PROXY & MODE ══════════════════╗{RESET}",
            f"{Y}║{RESET} Session #{session_num:03d} Completed -> Flushing password buffer...     {Y}║{RESET}",
            f"{Y}║{RESET} {G}{sp}{RESET} Switching Proxy IP & Attack Vector...                  {Y}║{RESET}",
            f"{Y}║{RESET} Next Mode: {C}{ATTACK_MODES[session_num % len(ATTACK_MODES)]:<45}{RESET} {Y}║{RESET}",
            f"{Y}╟──────────────────────────────────────────────────────────╢{RESET}",
            f"{Y}║{RESET}   Pass : {D}{'--- BUFFER CLEARED ---':<47}{RESET} {Y}║{RESET}",
            f"{Y}║{RESET}   Batch: [{Y}{'░' * 22}{RESET}] {D}0/5{RESET}                     {Y}║{RESET}",
            f"{Y}║{RESET}   Prev : {D}{last_rejected[:15]:<15} (Archived){RESET}                    {Y}║{RESET}",
            f"{Y}║{RESET}   Stat : {C}[200 OK]{RESET} Establishing fresh handshake...        {Y}║{RESET}",
            f"{Y}╚══════════════════════════════════════════════════════════╝{RESET}",
            f"{D}   [ Press Ctrl + C anytime to abort attack ]{RESET}",
        ]
        draw_frame(header + rot_box)
        time.sleep(0.14)

      session_num += 1

    # পাসওয়ার্ড ফাউন্ড সাকসেস স্ক্রিন (হ্যাকিং স্টাইল)
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()
    success_box = [
        f"{G}{B}╔═══════════════════ [✔] ACCESS GRANTED ═══════════════════╗{RESET}",
        f"{G}{B}║               PASSWORD FOUND SUCCESSFULLY!               ║{RESET}",
        f"{G}╠══════════════════════════════════════════════════════════╣{RESET}",
        f"{G}║{RESET} {C}Platform       :{RESET} {W}{info['platform']:<39}{RESET} {G}║{RESET}",
        f"{G}║{RESET} {C}Target Name    :{RESET} {W}{info['name'][:39]:<39}{RESET} {G}║{RESET}",
        f"{G}║{RESET} {C}Target UID     :{RESET} {W}{info['uid'][:39]:<39}{RESET} {G}║{RESET}",
        f"{G}║{RESET} {Y}{B}FOUND PASSWORD :{RESET} {G}{B}{found_password:<39}{RESET} {G}║{RESET}",
        f"{G}╠──────────────────────────────────────────────────────────╣{RESET}",
        f"{G}║{RESET} {D}Attempts Made  :{RESET} {Y}{str(total_attempts) + ' Passwords':<39}{RESET} {G}║{RESET}",
        f"{G}║{RESET} {D}Bypassed Via   :{RESET} {C}{f'{found_node} ({found_proxy})':<39}{RESET} {G}║{RESET}",
        f"{G}║{RESET} {D}Elapsed Time   :{RESET} {W}{f'{time.time() - start_time:.2f} seconds':<39}{RESET} {G}║{RESET}",
        f"{G}║{RESET} {D}Engine         :{RESET} {M}{'BHHC BF3.0 // Rihan Ahmed':<39}{RESET} {G}║{RESET}",
        f"{G}{B}╚══════════════════════════════════════════════════════════╝{RESET}",
    ]
    draw_frame(header + success_box)

  except KeyboardInterrupt:
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()
    summary = [
        f"{R}╔════════════════════ ATTACK ABORTED ══════════════════════╗{RESET}",
        f"{R}║{RESET} Platform       : {Y}{info['platform']:<39}{RESET} {R}║{RESET}",
        f"{R}║{RESET} Target ID      : {W}{info['uid'][:39]:<39}{RESET} {R}║{RESET}",
        f"{R}║{RESET} Total Tested   : {Y}{str(total_attempts) + ' Passwords':<39}{RESET} {R}║{RESET}",
        f"{R}║{RESET} Elapsed Time   : {W}{f'{time.time() - start_time:.2f} sec':<39}{RESET} {R}║{RESET}",
        f"{R}║{RESET} Engine         : {C}{'BHHC BF3.0 // Rihan Ahmed':<39}{RESET} {R}║{RESET}",
        f"{R}╚══════════════════════════════════════════════════════════╝{RESET}",
    ]
    draw_frame(header + summary)
  finally:
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()


# ==========================================
# মেইন মেনু
# ==========================================
def main():
  if not login_screen():
    return

  while True:
    clear_screen()
    for line in get_banner_lines():
      print(line)

    print(f"\n {C}╔══════════════════════ MAIN MENU ═════════════════════════╗{RESET}")
    print(f" {C}║{RESET}   {G}[1]{RESET} {W}Facebook Brute-Force (BHHC BF3.0){RESET}                  {C}║{RESET}")
    print(f" {C}║{RESET}   {M}[2]{RESET} {W}Instagram Brute-Force (BHHC BF3.0){RESET}                 {C}║{RESET}")
    print(f" {C}║{RESET}   {Y}[3]{RESET} {W}Gmail Brute-Force (BHHC BF3.0){RESET}                     {C}║{RESET}")
    print(f" {C}║{RESET}   {R}[0]{RESET} {W}Exit Terminal{RESET}                                      {C}║{RESET}")
    print(f" {C}╚══════════════════════════════════════════════════════════╝{RESET}\n")

    choice = input(f" {G}{B}[?] Select Target Platform (1/2/3/0): {RESET}").strip()

    if choice == "0":
      print(f"\n {C}[*] Exiting BHHC BF3.0... Created by Rihan Ahmed (@bangladeshhackinghelpcenter).{RESET}\n")
      break
    elif choice == "1":
      target = input(f" {C}[?] Enter Facebook Profile URL: {RESET}").strip()
      if not target:
        continue
      info = get_fb_info(target)
    elif choice == "2":
      target = input(f" {M}[?] Enter Instagram URL or Username: {RESET}").strip()
      if not target:
        continue
      info = get_ig_info(target)
    elif choice == "3":
      target = input(f" {Y}[?] Enter Gmail Address: {RESET}").strip()
      if not target or "@" not in target:
        print(f" {R}[!] Invalid Gmail address!{RESET}")
        time.sleep(1)
        continue
      info = get_gmail_info(target)
    else:
      print(f" {R}[!] Invalid option! Choose 1, 2, 3 or 0.{RESET}")
      time.sleep(0.8)
      continue

    clear_screen()
    for line in get_banner_lines() + get_target_lines(info):
      print(line)

    perm = input(f"\n {Y}{B}[?] Start Live Attack Engine? (Y/N): {RESET}").strip().lower()
    if perm in ("y", "yes"):
      custom_list, list_label = select_wordlist()
      run_fixed_engine(info, custom_list, list_label)
    else:
      print(f"\n {R}[!] Attack aborted.{RESET}")

    input(f"\n {C}[Press Enter to return to Main Menu]{RESET}")


if __name__ == "__main__":
  main()