import sys
import os

# os.environ['DISPLAY'] = ':0'

import pyautogui

def main():
    print('Готов к сканированию...')

    try:
        while True:
            data = input()

            if data:
                print('Считано')

                move_and_click()

    except KeyboardInterrupt:
        print('Работа программы завершена')
        sys.exit(0)

def move_and_click():
    screenWidth, screenHeight = pyautogui.size()
    print(screenWidth, screenHeight)

    currentMouseX, currentMouseY = pyautogui.position()
    print(currentMouseX, currentMouseY)

    pyautogui.click(56, 116)


if __name__ == '__main__':
    main()