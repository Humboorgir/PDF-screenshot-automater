F11::
    WinGet, hwnd, ID, A
    WinSet, Style, -0xC40000, ahk_id %hwnd%
    WinMove, ahk_id %hwnd%, , 0, 0, %A_ScreenWidth%, %A_ScreenHeight%
return