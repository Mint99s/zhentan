# -*- coding: utf-8 -*-
"""侦探推理游戏主程序"""

import pygame
import sys
import os

from config import *
from game import Game

def main():
    """游戏主函数"""
    # 设置UTF-8编码
    os.environ['PYGAME_FREETYPE'] = '1'
    sys.stdout.reconfigure(encoding='utf-8')
    
    # 初始化Pygame
    pygame.init()
    pygame.font.init()
    
    # 设置中文字体
    global font_small, font_medium, font_large, font_title
    font_paths = [
        "C:/Windows/Fonts/simhei.ttf",
        "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/simsun.ttc",
    ]
    
    for font_path in font_paths:
        if os.path.exists(font_path):
            try:
                font_small = pygame.font.Font(font_path, FONT_SIZE_SMALL)
                font_medium = pygame.font.Font(font_path, FONT_SIZE_MEDIUM)
                font_large = pygame.font.Font(font_path, FONT_SIZE_LARGE)
                font_title = pygame.font.Font(font_path, FONT_SIZE_TITLE)
                break
            except:
                continue
    else:
        font_small = pygame.font.Font(None, FONT_SIZE_SMALL)
        font_medium = pygame.font.Font(None, FONT_SIZE_MEDIUM)
        font_large = pygame.font.Font(None, FONT_SIZE_LARGE)
        font_title = pygame.font.Font(None, FONT_SIZE_TITLE)
    
    # 创建屏幕
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(TITLE)
    
    # 创建时钟
    clock = pygame.time.Clock()
    
    # 创建游戏实例
    game = Game(screen, font_small, font_medium, font_large, font_title)
    
    # 游戏主循环
    running = True
    while running:
        # 处理事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                game.handle_event(event)
        
        # 更新游戏
        game.update()
        
        # 绘制游戏
        game.draw()
        
        # 更新显示
        pygame.display.flip()
        
        # 控制帧率
        clock.tick(FPS)
    
    # 退出游戏
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
