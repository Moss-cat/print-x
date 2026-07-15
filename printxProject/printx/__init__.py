import time as t
import colorama as c
c.init(autoreset=True)

COLORS={
    "white":c.Fore.WHITE,
    "cyan":c.Fore.CYAN,
    "green":c.Fore.GREEN,
    "black":c.Fore.BLACK,
    "red":c.Fore.RED,
    "magenta":c.Fore.MAGENTA,
    "yellow":c.Fore.YELLOW,
    "blue":c.Fore.BLUE,
    "light_blue":c.Fore.LIGHTBLUE_EX,
    "light_red":c.Fore.LIGHTRED_EX,
    "light_black":c.Fore.LIGHTBLACK_EX,
    "light_yellow":c.Fore.LIGHTYELLOW_EX,
    "light_magenta":c.Fore.LIGHTMAGENTA_EX,
    "light_cyan":c.Fore.LIGHTCYAN_EX,
    "light_green":c.Fore.LIGHTGREEN_EX
}

BG_COLORS={
    "bg_cyan":c.Back.CYAN,
    "bg_green":c.Back.GREEN,
    "bg_black":c.Back.BLACK,
    "bg_red":c.Back.RED,
    "bg_magenta":c.Back.MAGENTA,
    "bg_yellow":c.Back.YELLOW,
    "bg_blue":c.Back.BLUE,
    "bg_light_blue":c.Back.LIGHTBLUE_EX,
    "bg_light_red":c.Back.LIGHTRED_EX,
    "bg_light_black":c.Back.LIGHTBLACK_EX,
    "bg_light_yellow":c.Back.LIGHTYELLOW_EX,
    "bg_light_magenta":c.Back.LIGHTMAGENTA_EX,
    "bg_light_cyan":c.Back.LIGHTCYAN_EX,
    "bg_light_green":c.Back.LIGHTGREEN_EX,
    }


def output(out,sep="",end="\n",times=1,content="",interval=0):
    for i in range(times):
        print(f"{out}"+content,sep=sep,end=end,flush=True)
        t.sleep(interval)
def printlist(lst,sep):
    for i in range(len(lst)):
        print(lst[i],end=sep)
    print()
def paint(change="",delay=0,color=None,bgcolor=None,flush=True):
    t.sleep(delay)
    fg = COLORS.get(color, "") if isinstance(color, str) else (color or "")
    bg = BG_COLORS.get(bgcolor, "") if isinstance(bgcolor, str) else (bgcolor or "")
    print(f"\r{fg}{bg}{change}\033[K", end="", flush=flush)