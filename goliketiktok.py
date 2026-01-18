#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════╗
║           GOLIKE TIKTOK TOOL PRO - KHANGDEVX EDITION         ║
║                      Version 2.0                              ║
╚══════════════════════════════════════════════════════════════╝
"""

import os
import sys
import time
import json
import random
import threading
import platform
import subprocess
import webbrowser
import shutil
from datetime import datetime
from typing import Optional, Dict, List, Any
from itertools import cycle

# ═══════════════════════════════════════════════════════════════
#                    AUTO INSTALL PACKAGES
# ═══════════════════════════════════════════════════════════════

def install_packages():
    packages = ['requests', 'rich']
    for package in packages:
        try:
            __import__(package)
        except ImportError:
            print(f"📦 Installing {package}...")
            os.system(f"{sys.executable} -m pip install {package} -q")

install_packages()

import requests
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from rich.live import Live
from rich.text import Text
from rich.align import Align
from rich.box import DOUBLE, ROUNDED, HEAVY, DOUBLE_EDGE, MINIMAL
from rich.style import Style
from rich import print as rprint

console = Console()

# ═══════════════════════════════════════════════════════════════
#                      RAINBOW COLORS
# ═══════════════════════════════════════════════════════════════

class RainbowColors:
    """Rainbow color definitions and utilities"""
    
    # Full rainbow spectrum
    RAINBOW = [
        '\033[38;2;255;0;0m',      # Red
        '\033[38;2;255;127;0m',    # Orange
        '\033[38;2;255;255;0m',    # Yellow
        '\033[38;2;0;255;0m',      # Green
        '\033[38;2;0;255;255m',    # Cyan
        '\033[38;2;0;127;255m',    # Light Blue
        '\033[38;2;0;0;255m',      # Blue
        '\033[38;2;127;0;255m',    # Purple
        '\033[38;2;255;0;255m',    # Magenta
        '\033[38;2;255;0;127m',    # Pink
    ]
    
    # Neon colors
    NEON = [
        '\033[38;2;255;0;102m',    # Neon Pink
        '\033[38;2;0;255;255m',    # Neon Cyan
        '\033[38;2;57;255;20m',    # Neon Green
        '\033[38;2;255;255;0m',    # Neon Yellow
        '\033[38;2;255;95;31m',    # Neon Orange
        '\033[38;2;191;0;255m',    # Neon Purple
    ]
    
    # Fire colors
    FIRE = [
        '\033[38;2;255;0;0m',
        '\033[38;2;255;69;0m',
        '\033[38;2;255;140;0m',
        '\033[38;2;255;215;0m',
        '\033[38;2;255;255;0m',
    ]
    
    # Ocean colors
    OCEAN = [
        '\033[38;2;0;0;139m',
        '\033[38;2;0;0;205m',
        '\033[38;2;0;191;255m',
        '\033[38;2;0;255;255m',
        '\033[38;2;127;255;212m',
    ]
    
    RESET = '\033[0m'
    BOLD = '\033[1m'
    BLINK = '\033[5m'
    
    # Brightness levels
    BRIGHT = '\033[1m'
    DIM = '\033[2m'
    NORMAL = '\033[22m'

# ═══════════════════════════════════════════════════════════════
#                    ANIMATION EFFECTS
# ═══════════════════════════════════════════════════════════════

class AnimationEffects:
    """Beautiful animation effects"""
    
    @staticmethod
    def gradient_text(text: str, colors: List[str] = None) -> str:
        """Create gradient colored text"""
        if colors is None:
            colors = RainbowColors.RAINBOW
        
        result = ""
        color_cycle = cycle(colors)
        
        for char in text:
            if char != ' ' and char != '\n':
                result += f"{RainbowColors.BOLD}{next(color_cycle)}{char}"
            else:
                result += char
        
        return result + RainbowColors.RESET
    
    @staticmethod
    def wave_text(text: str, frame: int = 0) -> str:
        """Create wave effect on text"""
        colors = RainbowColors.RAINBOW
        result = ""
        
        for i, char in enumerate(text):
            if char != ' ' and char != '\n':
                color_idx = (i + frame) % len(colors)
                result += f"{RainbowColors.BOLD}{colors[color_idx]}{char}"
            else:
                result += char
        
        return result + RainbowColors.RESET
    
    @staticmethod
    def flash_text(text: str, bright: bool = True) -> str:
        """Create flashing effect"""
        brightness = RainbowColors.BRIGHT if bright else RainbowColors.DIM
        color = random.choice(RainbowColors.NEON)
        return f"{brightness}{color}{text}{RainbowColors.RESET}"
    
    @staticmethod
    def scrolling_text(text: str, width: int, position: int) -> str:
        """Create scrolling text effect"""
        padded = " " * width + text + " " * width
        start = position % len(padded)
        display = padded[start:start + width]
        return AnimationEffects.gradient_text(display)
    
    @staticmethod
    def typing_effect(text: str, delay: float = 0.02):
        """Typewriter effect with colors"""
        colors = RainbowColors.RAINBOW
        for i, char in enumerate(text):
            color = colors[i % len(colors)]
            sys.stdout.write(f"{RainbowColors.BOLD}{color}{char}{RainbowColors.RESET}")
            sys.stdout.flush()
            time.sleep(delay)
    
    @staticmethod
    def rainbow_box(text: str, width: int = 60) -> str:
        """Create rainbow bordered box"""
        colors = RainbowColors.RAINBOW
        lines = text.split('\n')
        max_len = max(len(line) for line in lines) if lines else width
        box_width = max(max_len + 4, width)
        
        # Top border
        result = ""
        for i in range(box_width):
            result += f"{colors[i % len(colors)]}═"
        result += f"{RainbowColors.RESET}\n"
        
        # Content
        for line in lines:
            padding = box_width - len(line) - 4
            result += f"{colors[0]}║{RainbowColors.RESET} "
            result += AnimationEffects.gradient_text(line)
            result += " " * padding
            result += f" {colors[5]}║{RainbowColors.RESET}\n"
        
        # Bottom border
        for i in range(box_width):
            result += f"{colors[(i + 5) % len(colors)]}═"
        result += RainbowColors.RESET
        
        return result

# ═══════════════════════════════════════════════════════════════
#                      SYSTEM UTILITIES
# ═══════════════════════════════════════════════════════════════

class SystemUtils:
    @staticmethod
    def get_os() -> str:
        system = platform.system().lower()
        if 'android' in system or os.path.exists('/data/data/com.termux'):
            return 'android'
        elif 'linux' in system:
            return 'linux'
        elif 'windows' in system:
            return 'windows'
        elif 'darwin' in system:
            return 'macos'
        return 'unknown'
    
    @staticmethod
    def clear_screen():
        os.system('cls' if SystemUtils.get_os() == 'windows' else 'clear')
    
    @staticmethod
    def get_terminal_size() -> tuple:
        try:
            size = shutil.get_terminal_size()
            return size.columns, size.lines
        except:
            return 80, 24
    
    @staticmethod
    def open_url(url: str) -> bool:
        try:
            current_os = SystemUtils.get_os()
            if current_os == 'android':
                subprocess.run(['termux-open-url', url], check=True, capture_output=True)
            elif current_os == 'windows':
                os.startfile(url)
            elif current_os == 'macos':
                subprocess.run(['open', url], check=True, capture_output=True)
            else:
                webbrowser.open(url)
            return True
        except:
            try:
                webbrowser.open(url)
                return True
            except:
                return False

# Enable Windows ANSI colors
if SystemUtils.get_os() == 'windows':
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    except:
        pass

# ═══════════════════════════════════════════════════════════════
#                      CONFIGURATION
# ═══════════════════════════════════════════════════════════════

class Config:
    VERSION = "2.0"
    AUTHOR = "KhangDevx"
    TIKTOK = "@khangprokiller"
    FACEBOOK = "https://www.facebook.com/khang.khang.854280/"
    AUTH_FILE = "Authorization.txt"
    BASE_URL = "https://gateway.golike.net/api"
    TIMEOUT = 15
    MAX_RETRIES = 3

# ═══════════════════════════════════════════════════════════════
#                    BEAUTIFUL BANNER
# ═══════════════════════════════════════════════════════════════

MAIN_BANNER = r"""
   sSSSSs    sSSs_sSSs    S.       .S   .S    S.     sSSs        sdSS_SSSSSSbs   .S   .S    S.   sdSS_SSSSSSbs    sSSs_sSSs     .S    S.   
 d%%%%SP   d%%SP~YS%%b   SS.     .SS  .SS    SS.   d%%SP        YSSS~S%SSSSSP  .SS  .SS    SS.  YSSS~S%SSSSSP   d%%SP~YS%%b   .SS    SS.  
d%S'      d%S'     `S%b  S%S     S%S  S%S    S&S  d%S'               S%S       S%S  S%S    S&S       S%S       d%S'     `S%b  S%S    S&S  
S%S       S%S       S%S  S%S     S%S  S%S    d*S  S%S                S%S       S%S  S%S    d*S       S%S       S%S       S%S  S%S    d*S  
S&S       S&S       S&S  S&S     S&S  S&S   .S*S  S&S                S&S       S&S  S&S   .S*S       S&S       S&S       S&S  S&S   .S*S  
S&S       S&S       S&S  S&S     S&S  S&S_sdSSS   S&S_Ss             S&S       S&S  S&S_sdSSS        S&S       S&S       S&S  S&S_sdSSS   
S&S       S&S       S&S  S&S     S&S  S&S~YSSY%b  S&S~SP             S&S       S&S  S&S~YSSY%b       S&S       S&S       S&S  S&S~YSSY%b  
S&S sSSs  S&S       S&S  S&S     S&S  S&S    `S%  S&S                S&S       S&S  S&S    `S%       S&S       S&S       S&S  S&S    `S%  
S*b `S%%  S*b       d*S  S*b     S*S  S*S     S%  S*b                S*S       S*S  S*S     S%       S*S       S*b       d*S  S*S     S%  
S*S   S%  S*S.     .S*S  S*S.    S*S  S*S     S&  S*S.               S*S       S*S  S*S     S&       S*S       S*S.     .S*S  S*S     S&  
 SS_sSSS   SSSbs_sdSSS    SSSbs  S*S  S*S     S&   SSSbs             S*S       S*S  S*S     S&       S*S        SSSbs_sdSSS   S*S     S&  
  Y~YSSY    YSSP~YSSY      YSSP  S*S  S*S     SS    YSSP             S*S       S*S  S*S     SS       S*S         YSSP~YSSY    S*S     SS  
                                 SP   SP                             SP        SP   SP               SP                       SP          
                                 Y    Y                              Y         Y    Y                Y                        Y           
"""

class BeautifulUI:
    """Beautiful UI with rainbow effects"""
    
    @staticmethod
    def animated_banner(duration: float = 3.0):
        """Display animated rainbow banner"""
        SystemUtils.clear_screen()
        
        lines = MAIN_BANNER.split('\n')
        frames = int(duration * 10)
        
        # Wave animation
        for frame in range(frames):
            SystemUtils.clear_screen()
            
            # Print banner with wave effect
            for line_idx, line in enumerate(lines):
                colored_line = ""
                for char_idx, char in enumerate(line):
                    if char != ' ':
                        # Calculate color based on position and frame
                        color_idx = (char_idx + line_idx + frame) % len(RainbowColors.RAINBOW)
                        colored_line += f"{RainbowColors.BOLD}{RainbowColors.RAINBOW[color_idx]}{char}"
                    else:
                        colored_line += char
                print(colored_line + RainbowColors.RESET)
            
            time.sleep(0.1)
        
        # Final static gradient
        SystemUtils.clear_screen()
        for line_idx, line in enumerate(lines):
            colored_line = ""
            for char_idx, char in enumerate(line):
                if char != ' ':
                    color_idx = (char_idx + line_idx) % len(RainbowColors.RAINBOW)
                    colored_line += f"{RainbowColors.BOLD}{RainbowColors.RAINBOW[color_idx]}{char}"
                else:
                    colored_line += char
            print(colored_line + RainbowColors.RESET)
    
    @staticmethod
    def show_banner_static():
        """Show static rainbow banner (faster)"""
        SystemUtils.clear_screen()
        lines = MAIN_BANNER.split('\n')
        
        for line_idx, line in enumerate(lines):
            colored_line = ""
            for char_idx, char in enumerate(line):
                if char != ' ':
                    color_idx = (char_idx + line_idx) % len(RainbowColors.RAINBOW)
                    colored_line += f"{RainbowColors.BOLD}{RainbowColors.RAINBOW[color_idx]}{char}"
                else:
                    colored_line += char
            print(colored_line + RainbowColors.RESET)
            time.sleep(0.02)  # Small delay for effect
    
    @staticmethod
    def show_info_panel():
        """Display info panel with rainbow effects"""
        
        # Separator
        separator = ""
        for i in range(90):
            separator += f"{RainbowColors.RAINBOW[i % len(RainbowColors.RAINBOW)]}═"
        print(separator + RainbowColors.RESET)
        
        # Info items with icons
        info_items = [
            ("🔥", "Tool", "TikTok Auto Tool Pro", "red"),
            ("👨‍💻", "Author", Config.AUTHOR, "green"),
            ("📱", "TikTok", Config.TIKTOK, "cyan"),
            ("📘", "Facebook", Config.FACEBOOK, "blue"),
            ("🔢", "Version", Config.VERSION, "yellow"),
            ("💻", "System", SystemUtils.get_os().upper(), "magenta"),
            ("⏰", "Time", datetime.now().strftime('%Y-%m-%d %H:%M:%S'), "white"),
        ]
        
        for icon, key, value, color in info_items:
            line = f"  {icon} "
            line += AnimationEffects.gradient_text(f"{key}: ")
            
            # Color the value
            color_code = {
                'red': '\033[38;2;255;0;0m',
                'green': '\033[38;2;0;255;0m',
                'cyan': '\033[38;2;0;255;255m',
                'magenta': '\033[38;2;255;0;255m',
                'yellow': '\033[38;2;255;255;0m',
                'blue': '\033[38;2;0;127;255m',
                'white': '\033[38;2;255;255;255m',
            }.get(color, '\033[37m')
            
            line += f"{RainbowColors.BOLD}{color_code}{value}{RainbowColors.RESET}"
            print(line)
        
        print(separator + RainbowColors.RESET)
        
        # Warning with blinking effect
        warning = "  ⚠️  Tool hỗ trợ: Windows • Linux • macOS • Android (Termux)"
        print(AnimationEffects.gradient_text(warning))
        print(separator + RainbowColors.RESET)
        print()
    
    @staticmethod
    def show_menu():
        """Display rainbow menu"""
        menu_items = [
            ("1", "🎯", "Vào Tool TikTok", "Bắt đầu làm nhiệm vụ"),
            ("2", "🗑️", "Xóa Authorization", "Xóa token đã lưu"),
            ("3", "📊", "Xem thống kê", "Thống kê phiên làm việc"),
            ("4", "📖", "Hướng dẫn", "Cách sử dụng tool"),
            ("0", "🚪", "Thoát", "Thoát khỏi tool"),
        ]
        
        # Menu header with gradient
        header = "╔══════════════════════════════════════════════════════════════╗"
        print(AnimationEffects.gradient_text(header))
        
        title = "║                    🌈 MENU CHÍNH 🌈                          ║"
        print(AnimationEffects.gradient_text(title))
        
        mid = "╠══════════════════════════════════════════════════════════════╣"
        print(AnimationEffects.gradient_text(mid))
        
        for num, icon, title, desc in menu_items:
            # Number with color
            num_color = RainbowColors.RAINBOW[int(num) % len(RainbowColors.RAINBOW)] if num.isdigit() else RainbowColors.RAINBOW[0]
            
            line = f"║  {num_color}{RainbowColors.BOLD}[{num}]{RainbowColors.RESET} "
            line += f"{icon} "
            line += AnimationEffects.gradient_text(f"{title:<20}")
            line += f"\033[38;2;150;150;150m{desc:<25}{RainbowColors.RESET}"
            line += " ║"
            print(line)
        
        footer = "╚══════════════════════════════════════════════════════════════╝"
        print(AnimationEffects.gradient_text(footer))
        print()
    
    @staticmethod
    def show_loading(message: str = "Loading", duration: float = 2):
        """Show rainbow loading animation"""
        spinners = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
        colors = RainbowColors.RAINBOW
        
        frames = int(duration * 10)
        for i in range(frames):
            spinner = spinners[i % len(spinners)]
            color = colors[i % len(colors)]
            
            # Progress bar
            progress = int((i / frames) * 30)
            bar = f"{'█' * progress}{'░' * (30 - progress)}"
            bar_colored = AnimationEffects.gradient_text(bar)
            
            sys.stdout.write(f"\r  {color}{RainbowColors.BOLD}{spinner}{RainbowColors.RESET} {AnimationEffects.gradient_text(message)} {bar_colored} {int((i/frames)*100)}%")
            sys.stdout.flush()
            time.sleep(duration / frames)
        
        print(f"\r  ✅ {AnimationEffects.gradient_text(message + ' - Hoàn tất!')}                              ")
    
    @staticmethod
    def show_success(message: str):
        """Show success message with rainbow effect"""
        border = AnimationEffects.gradient_text("╔" + "═" * 60 + "╗")
        content = f"║  ✅ {RainbowColors.BOLD}\033[38;2;0;255;0m{message}{RainbowColors.RESET}"
        content += " " * (60 - len(message) - 5) + "║"
        footer = AnimationEffects.gradient_text("╚" + "═" * 60 + "╝")
        
        print(border)
        print(content)
        print(footer)
    
    @staticmethod
    def show_error(message: str):
        """Show error message"""
        border = f"\033[38;2;255;0;0m╔{'═' * 60}╗{RainbowColors.RESET}"
        content = f"\033[38;2;255;0;0m║  ❌ {RainbowColors.BOLD}{message}{RainbowColors.RESET}"
        content += " " * max(0, 60 - len(message) - 5) + f"\033[38;2;255;0;0m║{RainbowColors.RESET}"
        footer = f"\033[38;2;255;0;0m╚{'═' * 60}╝{RainbowColors.RESET}"
        
        print(border)
        print(content)
        print(footer)
    
    @staticmethod
    def show_warning(message: str):
        """Show warning message"""
        border = f"\033[38;2;255;255;0m╔{'═' * 60}╗{RainbowColors.RESET}"
        content = f"\033[38;2;255;255;0m║  ⚠️  {RainbowColors.BOLD}{message}{RainbowColors.RESET}"
        content += " " * max(0, 60 - len(message) - 6) + f"\033[38;2;255;255;0m║{RainbowColors.RESET}"
        footer = f"\033[38;2;255;255;0m╚{'═' * 60}╝{RainbowColors.RESET}"
        
        print(border)
        print(content)
        print(footer)
    
    @staticmethod
    def rainbow_input(prompt: str) -> str:
        """Input with rainbow prompt"""
        return input(f"{AnimationEffects.gradient_text('👉 ' + prompt)}")
    
    @staticmethod
    def countdown_rainbow(seconds: int, message: str = "Đang chờ"):
        """Rainbow countdown animation"""
        for remaining in range(seconds, 0, -1):
            # Create progress bar
            progress = int(((seconds - remaining) / seconds) * 40)
            bar = "█" * progress + "░" * (40 - progress)
            
            # Animate colors
            display = f"\r  {AnimationEffects.wave_text('⏳ ' + message, seconds - remaining)} "
            display += f"[{AnimationEffects.gradient_text(bar)}] "
            display += f"{AnimationEffects.flash_text(f'{remaining}s')}"
            
            sys.stdout.write(display + "  ")
            sys.stdout.flush()
            time.sleep(1)
        
        print(f"\r  ✅ {AnimationEffects.gradient_text('Hoàn tất!')}                                                    ")

# ═══════════════════════════════════════════════════════════════
#                         API CLASS
# ═══════════════════════════════════════════════════════════════

class GolikeAPI:
    def __init__(self, authorization: str):
        self.authorization = authorization
        self.session = requests.Session()
        self.session.headers.update({
            'Accept-Language': 'vi,en-US;q=0.9,en;q=0.8',
            'Referer': 'https://app.golike.net/',
            'Sec-Ch-Ua': '"Not A(Brand";v="99", "Google Chrome";v="121", "Chromium";v="121"',
            'Sec-Ch-Ua-Mobile': '?0',
            'Sec-Ch-Ua-Platform': 'Windows',
            'Sec-Fetch-Dest': 'empty',
            'Sec-Fetch-Mode': 'cors',
            'Sec-Fetch-Site': 'same-site',
            'T': 'VFZSak1FMTZZM3BOZWtFd1RtYzlQUT09',
            'User-Agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36',
            'Authorization': authorization,
            'Content-Type': 'application/json;charset=utf-8'
        })
    
    def _request(self, method: str, endpoint: str, **kwargs) -> Dict:
        url = f"{Config.BASE_URL}/{endpoint}"
        
        for attempt in range(Config.MAX_RETRIES):
            try:
                response = self.session.request(method, url, timeout=Config.TIMEOUT, **kwargs)
                return response.json()
            except Exception as e:
                if attempt < Config.MAX_RETRIES - 1:
                    time.sleep(2)
                    continue
                return {"status": 0, "error": str(e)}
        
        return {"status": 0, "error": "Max retries exceeded"}
    
    def get_accounts(self) -> Dict:
        return self._request('GET', 'tiktok-account')
    
    def get_job(self, account_id: str) -> Dict:
        params = {'account_id': account_id, 'data': 'null'}
        return self._request('GET', 'advertising/publishers/tiktok/jobs', params=params)
    
    def complete_job(self, ads_id: str, account_id: str) -> Dict:
        json_data = {
            'ads_id': ads_id,
            'account_id': account_id,
            'async': True,
            'data': None
        }
        return self._request('POST', 'advertising/publishers/tiktok/complete-jobs', json=json_data)
    
    def skip_job(self, ads_id: str, object_id: str, account_id: str, job_type: str) -> Dict:
        report_data = {
            'description': 'Báo cáo hoàn thành thất bại',
            'users_advertising_id': ads_id,
            'type': 'ads',
            'provider': 'tiktok',
            'fb_id': account_id,
            'error_type': 6
        }
        self._request('POST', 'report/send', json=report_data)
        
        skip_data = {
            'ads_id': ads_id,
            'object_id': object_id,
            'account_id': account_id,
            'type': job_type
        }
        return self._request('POST', 'advertising/publishers/tiktok/skip-jobs', json=skip_data)

# ═══════════════════════════════════════════════════════════════
#                    STATISTICS TRACKER
# ═══════════════════════════════════════════════════════════════

class StatsTracker:
    def __init__(self):
        self.start_time = datetime.now()
        self.total_jobs = 0
        self.success_jobs = 0
        self.failed_jobs = 0
        self.skipped_jobs = 0
        self.total_earnings = 0
    
    def add_success(self, earnings: float):
        self.total_jobs += 1
        self.success_jobs += 1
        self.total_earnings += earnings
    
    def add_failure(self):
        self.total_jobs += 1
        self.failed_jobs += 1
    
    def add_skip(self):
        self.skipped_jobs += 1
    
    @property
    def success_rate(self) -> float:
        if self.total_jobs == 0:
            return 0
        return (self.success_jobs / self.total_jobs) * 100
    
    @property
    def uptime(self) -> str:
        delta = datetime.now() - self.start_time
        hours, remainder = divmod(int(delta.total_seconds()), 3600)
        minutes, seconds = divmod(remainder, 60)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    
    def display(self):
        """Display stats with rainbow effects"""
        header = AnimationEffects.gradient_text("╔════════════════════════════════════════════════════════════════════╗")
        title = "║                    📊 THỐNG KÊ PHIÊN LÀM VIỆC 📊                   ║"
        mid = AnimationEffects.gradient_text("╠════════════════════════════════════════════════════════════════════╣")
        footer = AnimationEffects.gradient_text("╚════════════════════════════════════════════════════════════════════╝")
        
        print(header)
        print(AnimationEffects.gradient_text(title))
        print(mid)
        
        # Stats rows
        stats = [
            ("⏱️  Thời gian chạy", self.uptime, "\033[38;2;0;255;255m"),
            ("📦 Tổng Job", str(self.total_jobs), "\033[38;2;0;127;255m"),
            ("✅ Thành công", str(self.success_jobs), "\033[38;2;0;255;0m"),
            ("❌ Thất bại", str(self.failed_jobs), "\033[38;2;255;0;0m"),
            ("⏭️  Đã bỏ qua", str(self.skipped_jobs), "\033[38;2;255;255;0m"),
            ("📈 Tỷ lệ thành công", f"{self.success_rate:.1f}%", "\033[38;2;0;255;0m" if self.success_rate >= 70 else "\033[38;2;255;0;0m"),
            ("💰 Tổng thu nhập", f"{self.total_earnings:,.0f} xu", "\033[38;2;255;215;0m"),
            ("💵 TB/Job", f"{self.total_earnings/max(1, self.success_jobs):.0f} xu", "\033[38;2;0;255;0m"),
        ]
        
        for label, value, color in stats:
            line = f"║  {AnimationEffects.gradient_text(label)}: {color}{RainbowColors.BOLD}{value}{RainbowColors.RESET}"
            # Padding
            visible_len = len(label) + len(value) + 4
            padding = 68 - visible_len
            line += " " * max(0, padding) + "║"
            print(line)
        
        print(footer)

# ═══════════════════════════════════════════════════════════════
#                      MAIN APPLICATION
# ═══════════════════════════════════════════════════════════════

class TikTokToolPro:
    def __init__(self):
        self.api: Optional[GolikeAPI] = None
        self.stats = StatsTracker()
        self.accounts_data: Dict = {}
        self.account_id: str = ""
        self.delay: int = 15
        self.retry_on_fail: bool = True
        self.max_fails: int = 5
        self.job_types: List[str] = ["follow", "like"]
        self.previous_job: Optional[Dict] = None
        self.fail_count: int = 0
        self.running: bool = False
    
    def load_authorization(self) -> str:
        if os.path.exists(Config.AUTH_FILE):
            with open(Config.AUTH_FILE, 'r') as f:
                return f.read().strip()
        return ""
    
    def save_authorization(self, auth: str):
        with open(Config.AUTH_FILE, 'w') as f:
            f.write(auth)
    
    def delete_authorization(self):
        if os.path.exists(Config.AUTH_FILE):
            os.remove(Config.AUTH_FILE)
            BeautifulUI.show_success("Đã xóa Authorization!")
        else:
            BeautifulUI.show_warning("File Authorization không tồn tại!")
    
    def show_accounts_table(self):
        """Display accounts with rainbow effects"""
        if not self.accounts_data.get("data"):
            BeautifulUI.show_error("Không có tài khoản TikTok nào!")
            return
        
        header = AnimationEffects.gradient_text("╔════════════════════════════════════════════════════════════════╗")
        title = "║              📱 DANH SÁCH TÀI KHOẢN TIKTOK 📱                  ║"
        mid = AnimationEffects.gradient_text("╠════════════════════════════════════════════════════════════════╣")
        footer = AnimationEffects.gradient_text("╚════════════════════════════════════════════════════════════════╝")
        
        print(header)
        print(AnimationEffects.gradient_text(title))
        print(mid)
        
        # Table header
        table_header = "║  STT  │       Username        │      Trạng thái      ║"
        print(AnimationEffects.gradient_text(table_header))
        print(AnimationEffects.gradient_text("╠═══════╪═══════════════════════╪══════════════════════╣"))
        
        for i, acc in enumerate(self.accounts_data["data"], 1):
            username = acc['unique_username'][:18]
            status = "🟢 Hoạt động"
            
            line = f"║  "
            line += f"{RainbowColors.BOLD}{RainbowColors.RAINBOW[i % len(RainbowColors.RAINBOW)]}{i:^3}{RainbowColors.RESET}"
            line += f"  │  "
            line += f"{RainbowColors.BOLD}\033[38;2;0;255;255m@{username:<19}{RainbowColors.RESET}"
            line += f"  │  "
            line += f"\033[38;2;0;255;0m{status:<17}{RainbowColors.RESET}"
            line += f"  ║"
            print(line)
        
        print(footer)
    
    def select_account(self) -> bool:
        self.show_accounts_table()
        
        while True:
            username = BeautifulUI.rainbow_input("Nhập Username (không có @): ").strip()
            
            for acc in self.accounts_data["data"]:
                if acc["unique_username"] == username:
                    self.account_id = acc["id"]
                    BeautifulUI.show_success(f"Đã chọn tài khoản: @{username}")
                    return True
            
            BeautifulUI.show_error("Không tìm thấy tài khoản!")
    
    def configure_settings(self):
        """Configure tool settings with rainbow UI"""
        print()
        print(AnimationEffects.gradient_text("╔════════════════════════════════════════════════════════════════╗"))
        print(AnimationEffects.gradient_text("║                    ⚙️  CẤU HÌNH TOOL ⚙️                        ║"))
        print(AnimationEffects.gradient_text("╚════════════════════════════════════════════════════════════════╝"))
        print()
        
        # Delay
        while True:
            try:
                delay_input = BeautifulUI.rainbow_input("Thời gian chờ mỗi job (giây, min 5): ")
                self.delay = int(delay_input.strip())
                if self.delay < 5:
                    BeautifulUI.show_warning("Thời gian tối thiểu là 5 giây!")
                    continue
                break
            except ValueError:
                BeautifulUI.show_error("Vui lòng nhập số!")
        
        # Retry
        retry = BeautifulUI.rainbow_input("Thử lại lần 2 nếu fail? (y/n): ").strip().lower()
        self.retry_on_fail = retry == 'y'
        
        # Max fails
        while True:
            try:
                max_fail_input = BeautifulUI.rainbow_input("Số job fail để đổi acc (0 = không đổi): ")
                self.max_fails = int(max_fail_input.strip())
                break
            except ValueError:
                BeautifulUI.show_error("Vui lòng nhập số!")
        
        # Job types
        print()
        print(AnimationEffects.gradient_text("  📋 CHỌN LOẠI NHIỆM VỤ:"))
        print(f"  {RainbowColors.RAINBOW[0]}[1]{RainbowColors.RESET} Chỉ Follow")
        print(f"  {RainbowColors.RAINBOW[2]}[2]{RainbowColors.RESET} Chỉ Like")
        print(f"  {RainbowColors.RAINBOW[4]}[3]{RainbowColors.RESET} Cả Follow và Like")
        
        while True:
            try:
                mode = int(BeautifulUI.rainbow_input("Chọn chế độ (1/2/3): ").strip())
                if mode == 1:
                    self.job_types = ["follow"]
                elif mode == 2:
                    self.job_types = ["like"]
                elif mode == 3:
                    self.job_types = ["follow", "like"]
                else:
                    BeautifulUI.show_error("Chỉ được nhập 1, 2 hoặc 3!")
                    continue
                break
            except ValueError:
                BeautifulUI.show_error("Vui lòng nhập số!")
        
        # Summary
        print()
        BeautifulUI.show_success("Cấu hình đã được lưu!")
        print(f"  ⏱️  Thời gian chờ: {AnimationEffects.gradient_text(f'{self.delay} giây')}")
        print(f"  🔄 Thử lại: {AnimationEffects.gradient_text('Có' if self.retry_on_fail else 'Không')}")
        print(f"  ❌ Đổi acc sau: {AnimationEffects.gradient_text(f'{self.max_fails} lần fail' if self.max_fails > 0 else 'Không đổi')}")
        print(f"  📋 Loại job: {AnimationEffects.gradient_text(', '.join(self.job_types).upper())}")
        print()
        time.sleep(2)
    
    def display_job_header(self):
        """Display job processing header"""
        SystemUtils.clear_screen()
        
        # Mini banner
        mini_banner = "═══ 🌈 GOLIKE TIKTOK PRO - ĐANG CHẠY 🌈 ═══"
        print(AnimationEffects.gradient_text(mini_banner))
        print()
        
        # Job table header
        header = "╔═════╦═══════════╦══════════╦══════════╦════════════╦═════════════╗"
        print(AnimationEffects.gradient_text(header))
        
        cols = "║ STT ║   Time    ║  Status  ║   Type   ║   Xu (+)   ║    Tổng     ║"
        print(AnimationEffects.gradient_text(cols))
        
        sep = "╠═════╬═══════════╬══════════╬══════════╬════════════╬═════════════╣"
        print(AnimationEffects.gradient_text(sep))
    
    def display_job_result(self, success: bool, job_type: str, earnings: float = 0):
        """Display single job result"""
        now = datetime.now().strftime("%H:%M:%S")
        
        if success:
            status = f"\033[38;2;0;255;0m✅ OK{RainbowColors.RESET}"
            earnings_str = f"\033[38;2;255;215;0m+{earnings:.0f}{RainbowColors.RESET}"
        else:
            status = f"\033[38;2;255;0;0m❌ FAIL{RainbowColors.RESET}"
            earnings_str = f"\033[38;2;255;0;0m0{RainbowColors.RESET}"
        
        type_color = "\033[38;2;0;255;255m" if job_type == "follow" else "\033[38;2;255;0;255m"
        
        line = f"║ {RainbowColors.RAINBOW[self.stats.total_jobs % len(RainbowColors.RAINBOW)]}{self.stats.total_jobs:^3}{RainbowColors.RESET} "
        line += f"║ {now} "
        line += f"║ {status:^18} "
        line += f"║ {type_color}{job_type.upper():^8}{RainbowColors.RESET} "
        line += f"║ {earnings_str:^18} "
        line += f"║ \033[38;2;255;215;0m{self.stats.total_earnings:>9,.0f} xu{RainbowColors.RESET} ║"
        
        print(line)
    
    def process_job(self, job_data: Dict) -> bool:
        """Process a single job"""
        try:
            ads_id = job_data["id"]
            link = job_data.get("link", "")
            object_id = job_data["object_id"]
            job_type = job_data["type"]
            
            # Check link
            if not link:
                self.stats.add_skip()
                self.api.skip_job(ads_id, object_id, self.account_id, job_type)
                return False
            
            # Check job type
            if job_type not in self.job_types:
                self.stats.add_skip()
                self.api.skip_job(ads_id, object_id, self.account_id, job_type)
                print(f"\r  {AnimationEffects.gradient_text(f'⏭️  Bỏ qua job {job_type.upper()}')}                    ")
                return False
            
            # Open link
            print(f"\r  {AnimationEffects.gradient_text('🔗 Đang mở link...')}                              ", end='')
            
            if not SystemUtils.open_url(link):
                self.stats.add_failure()
                self.api.skip_job(ads_id, object_id, self.account_id, job_type)
                self.display_job_result(False, job_type)
                return False
            
            print()
            # Countdown
            BeautifulUI.countdown_rainbow(self.delay, f"Thực hiện {job_type.upper()}")
            
            # Complete job
            print(f"\r  {AnimationEffects.gradient_text('💰 Đang nhận tiền...')}                           ", end='')
            result = self.api.complete_job(ads_id, self.account_id)
            
            # Retry if needed
            if result.get("status") != 200 and self.retry_on_fail:
                print(f"\r  {AnimationEffects.gradient_text('🔄 Thử lại lần 2...')}                         ", end='')
                time.sleep(2)
                result = self.api.complete_job(ads_id, self.account_id)
            
            print()
            
            if result.get("status") == 200:
                earnings = result["data"]["prices"]
                self.stats.add_success(earnings)
                self.fail_count = 0
                self.display_job_result(True, job_type, earnings)
                return True
            else:
                self.stats.add_failure()
                self.fail_count += 1
                self.api.skip_job(ads_id, object_id, self.account_id, job_type)
                self.display_job_result(False, job_type)
                return False
                
        except Exception as e:
            BeautifulUI.show_error(f"Lỗi: {str(e)}")
            return False
    
    def run_jobs(self):
        """Main job processing loop"""
        self.running = True
        self.fail_count = 0
        
        self.display_job_header()
        
        while self.running:
            try:
                # Check fail count
                if self.max_fails > 0 and self.fail_count >= self.max_fails:
                    print(AnimationEffects.gradient_text("╚═════╩═══════════╩══════════╩══════════╩════════════╩═════════════╝"))
                    BeautifulUI.show_warning(f"Đã fail {self.fail_count} lần! Cần đổi tài khoản.")
                    
                    if not self.select_account():
                        break
                    self.fail_count = 0
                    self.display_job_header()
                    continue
                
                # Get job
                spinner_chars = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
                for i, char in enumerate(spinner_chars * 3):
                    color = RainbowColors.RAINBOW[i % len(RainbowColors.RAINBOW)]
                    sys.stdout.write(f"\r  {color}{char}{RainbowColors.RESET} {AnimationEffects.gradient_text('Đang tìm nhiệm vụ...')}")
                    sys.stdout.flush()
                    time.sleep(0.1)
                
                job_response = self.api.get_job(self.account_id)
                
                if job_response.get("status") != 200:
                    print(f"\r  {AnimationEffects.gradient_text('⏳ Không có job mới, chờ 10 giây...')}                ")
                    time.sleep(10)
                    continue
                
                job_data = job_response.get("data", {})
                
                # Check duplicate
                if self.previous_job:
                    if (self.previous_job.get("link") == job_data.get("link") and
                        self.previous_job.get("type") == job_data.get("type")):
                        print(f"\r  {AnimationEffects.gradient_text('🔄 Job trùng, bỏ qua...')}                          ")
                        self.api.skip_job(job_data["id"], job_data["object_id"], self.account_id, job_data["type"])
                        time.sleep(2)
                        continue
                
                self.previous_job = job_data
                print()
                
                # Process job
                self.process_job(job_data)
                
            except KeyboardInterrupt:
                self.running = False
                print()
                print(AnimationEffects.gradient_text("╚═════╩═══════════╩══════════╩══════════╩════════════╩═════════════╝"))
                print()
                BeautifulUI.show_warning("Đã dừng tool!")
                break
            except Exception as e:
                BeautifulUI.show_error(f"Lỗi: {str(e)}")
                time.sleep(5)
        
        # Show final stats
        print()
        self.stats.display()
    
    def show_help(self):
        """Show help with rainbow effects"""
        SystemUtils.clear_screen()
        
        help_text = """
╔════════════════════════════════════════════════════════════════════╗
║                    📖 HƯỚNG DẪN SỬ DỤNG 📖                         ║
╠════════════════════════════════════════════════════════════════════╣
║                                                                    ║
║  🔑 BƯỚC 1: LẤY AUTHORIZATION                                     ║
║     • Đăng nhập vào app.golike.net                                 ║
║     • Nhấn F12 → Network → Tìm request có Authorization            ║
║     • Copy giá trị và paste vào tool                               ║
║                                                                    ║
║  📱 BƯỚC 2: THÊM TÀI KHOẢN TIKTOK                                  ║
║     • Vào app.golike.net → TikTok → Thêm tài khoản                 ║
║     • Đăng nhập TikTok của bạn                                     ║
║                                                                    ║
║  ⚙️  BƯỚC 3: CẤU HÌNH TOOL                                         ║
║     • Thời gian chờ: Nên để 15-20 giây                             ║
║     • Thử lại: Nên bật để tăng tỷ lệ thành công                    ║
║     • Đổi acc: Đặt 5-10 nếu có nhiều tài khoản                     ║
║                                                                    ║
║  💡 TIPS:                                                          ║
║     • Chạy vào giờ cao điểm (tối) để có nhiều job                  ║
║     • Có nhiều tài khoản để xoay vòng                              ║
║     • Kiểm tra kết nối mạng ổn định                                ║
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝
        """
        
        for line in help_text.split('\n'):
            print(AnimationEffects.gradient_text(line))
            time.sleep(0.03)
        
        input(f"\n  {AnimationEffects.gradient_text('Nhấn Enter để tiếp tục...')}")
    
    def run(self):
        """Main application entry point"""
        try:
            # Show animated banner on first load
            BeautifulUI.animated_banner(2)
            
            while True:
                # Show static banner for menu
                BeautifulUI.show_banner_static()
                BeautifulUI.show_info_panel()
                BeautifulUI.show_menu()
                
                choice = BeautifulUI.rainbow_input("Nhập lựa chọn của bạn: ").strip()
                
                if choice == '0':
                    SystemUtils.clear_screen()
                    goodbye = """
╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║          👋 CẢM ƠN BẠN ĐÃ SỬ DỤNG TOOL! 👋                        ║
║                                                                    ║
║     📱 TikTok: @khangprokiller - Kiếm Tiền Online                  ║
║     📘 Facebook: fb.com/khang.khang.854280                         ║
║                                                                    ║
║              🌈 HẸN GẶP LẠI BẠN LẦN SAU! 🌈                       ║
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝
                    """
                    for line in goodbye.split('\n'):
                        print(AnimationEffects.gradient_text(line))
                        time.sleep(0.05)
                    break
                
                elif choice == '1':
                    # Load authorization
                    auth = self.load_authorization()
                    
                    if not auth:
                        print()
                        auth = BeautifulUI.rainbow_input("Nhập Authorization: ").strip()
                        self.save_authorization(auth)
                    
                    self.api = GolikeAPI(auth)
                    
                    # Verify
                    print()
                    BeautifulUI.show_loading("Đang xác thực", 1.5)
                    self.accounts_data = self.api.get_accounts()
                    
                    if self.accounts_data.get("status") != 200:
                        BeautifulUI.show_error("Authorization không hợp lệ!")
                        self.delete_authorization()
                        time.sleep(2)
                        continue
                    
                    BeautifulUI.show_success("Đăng nhập thành công!")
                    time.sleep(1)
                    
                    # Select account
                    if not self.select_account():
                        continue
                    
                    # Configure
                    self.configure_settings()
                    
                    # Run
                    self.run_jobs()
                    
                    input(f"\n  {AnimationEffects.gradient_text('Nhấn Enter để quay lại menu...')}")
                
                elif choice == '2':
                    self.delete_authorization()
                    time.sleep(2)
                
                elif choice == '3':
                    SystemUtils.clear_screen()
                    BeautifulUI.show_banner_static()
                    print()
                    self.stats.display()
                    input(f"\n  {AnimationEffects.gradient_text('Nhấn Enter để tiếp tục...')}")
                
                elif choice == '4':
                    self.show_help()
                
                else:
                    BeautifulUI.show_error("Lựa chọn không hợp lệ!")
                    time.sleep(1)
                    
        except KeyboardInterrupt:
            print(f"\n\n  {AnimationEffects.gradient_text('👋 Tạm biệt!')}")
        except Exception as e:
            BeautifulUI.show_error(f"Lỗi nghiêm trọng: {str(e)}")

# ═══════════════════════════════════════════════════════════════
#                         ENTRY POINT
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    app = TikTokToolPro()
    app.run()