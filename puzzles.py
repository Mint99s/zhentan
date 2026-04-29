# -*- coding: utf-8 -*-
"""密码机关系统"""

import pygame
from config import *

class PuzzleManager:
    """谜题管理器"""
    
    def __init__(self, game):
        self.game = game
        self.current_puzzle = None
        self.input_text = ""
        self.puzzles = {}
        self.solved_puzzles = []
    
    def load_puzzles(self):
        """加载谜题"""
        # 书房保险箱密码
        self.puzzles["safe"] = {
            "id": "safe",
            "name": "书房保险箱",
            "description": "一个老式的保险箱，需要输入4位数字密码。\n提示：日记中提到'1947年那个改变一切的夏天...'",
            "password": "1947",
            "reward": "secret_diary"
        }
        
        # 卧室抽屉密码
        self.puzzles["drawer"] = {
            "id": "drawer",
            "name": "卧室抽屉",
            "description": "一个上锁的抽屉，需要输入3位数字密码。\n提示：损坏的手表指针停在9点45分...",
            "password": "945",
            "reward": "love_letter"
        }
    
    def set_current_puzzle(self, puzzle_id):
        """设置当前谜题"""
        if puzzle_id in self.puzzles:
            self.current_puzzle = self.puzzles[puzzle_id]
            self.input_text = ""
    
    def handle_event(self, event):
        """处理事件"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos
            
            # 检查关闭按钮
            close_rect = pygame.Rect(SCREEN_WIDTH - 60, 20, 40, 40)
            if close_rect.collidepoint(pos):
                self.game.state = self.game.previous_state
                self.game.previous_state = None
                return
            
            # 检查数字按钮
            self.handle_number_click(pos)
            
            # 检查确认按钮
            confirm_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 550, 200, 50)
            if confirm_rect.collidepoint(pos):
                self.check_password()
                return
            
            # 检查清除按钮
            clear_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 620, 200, 50)
            if clear_rect.collidepoint(pos):
                self.input_text = ""
                return
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.game.state = self.game.previous_state
                self.game.previous_state = None
            elif event.key == pygame.K_BACKSPACE:
                self.input_text = self.input_text[:-1]
            elif event.key == pygame.K_RETURN:
                self.check_password()
            elif event.unicode.isdigit():
                if self.current_puzzle:
                    max_length = len(self.current_puzzle["password"])
                    if len(self.input_text) < max_length:
                        self.input_text += event.unicode
    
    def handle_number_click(self, pos):
        """处理数字按钮点击"""
        if not self.current_puzzle:
            return
        
        max_length = len(self.current_puzzle["password"])
        
        # 数字键盘布局
        for i in range(1, 10):
            row = (i - 1) // 3
            col = (i - 1) % 3
            x = SCREEN_WIDTH // 2 - 150 + col * 100
            y = 350 + row * 70
            
            num_rect = pygame.Rect(x, y, 80, 60)
            if num_rect.collidepoint(pos):
                if len(self.input_text) < max_length:
                    self.input_text += str(i)
                return
        
        # 0键
        zero_rect = pygame.Rect(SCREEN_WIDTH // 2 - 50, 560, 80, 60)
        if zero_rect.collidepoint(pos):
            if len(self.input_text) < max_length:
                self.input_text += "0"
    
    def check_password(self):
        """检查密码"""
        if not self.current_puzzle:
            return
        
        if self.input_text == self.current_puzzle["password"]:
            # 密码正确
            self.solved_puzzles.append(self.current_puzzle["id"])
            self.game.solved_puzzles.append(self.current_puzzle["id"])
            
            # 给予奖励
            reward = self.current_puzzle["reward"]
            if reward and reward not in self.game.collected_evidence:
                self.game.add_evidence(reward)
                self.game.evidence_manager.mark_collected(reward)
            
            # 显示成功消息
            self.game.click_effect = "密码正确！获得新证据！"
            self.game.click_effect_timer = 60
            
            # 返回游戏
            self.game.state = self.game.previous_state
            self.game.previous_state = None
        else:
            # 密码错误
            self.game.click_effect = "密码错误，请重试..."
            self.game.click_effect_timer = 60
            self.input_text = ""
    
    def draw(self):
        """绘制谜题界面"""
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_large = self.game.font_large
        font_small = self.game.font_small
        
        # 绘制半透明背景
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(overlay, (0, 0, 0, 230), (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        screen.blit(overlay, (0, 0))
        
        # 绘制主面板
        panel_rect = pygame.Rect(SCREEN_WIDTH // 2 - 300, 100, 600, 600)
        pygame.draw.rect(screen, DARK_GRAY, panel_rect)
        pygame.draw.rect(screen, GOLD, panel_rect, 3)
        
        # 关闭按钮
        close_rect = pygame.Rect(SCREEN_WIDTH - 60, 20, 40, 40)
        pygame.draw.rect(screen, RED, close_rect)
        close_text = font_medium.render("×", True, WHITE)
        close_text_rect = close_text.get_rect(center=close_rect.center)
        screen.blit(close_text, close_text_rect)
        
        if not self.current_puzzle:
            error_text = font_medium.render("谜题加载失败", True, RED)
            error_rect = error_text.get_rect(center=panel_rect.center)
            screen.blit(error_text, error_rect)
            return
        
        # 谜题名称
        title_text = font_large.render(self.current_puzzle["name"], True, GOLD)
        title_rect = title_text.get_rect(centerx=panel_rect.centerx, top=panel_rect.top + 20)
        screen.blit(title_text, title_rect)
        
        # 谜题描述
        desc_lines = self.current_puzzle["description"].split('\n')
        for i, line in enumerate(desc_lines):
            desc_text = font_small.render(line, True, LIGHT_GRAY)
            desc_rect = desc_text.get_rect(centerx=panel_rect.centerx, top=panel_rect.top + 80 + i * 25)
            screen.blit(desc_text, desc_rect)
        
        # 密码输入显示
        display_rect = pygame.Rect(panel_rect.left + 100, panel_rect.top + 150, 400, 60)
        pygame.draw.rect(screen, BLACK, display_rect)
        pygame.draw.rect(screen, GOLD, display_rect, 2)
        
        # 显示输入的密码（用星号或数字）
        max_length = len(self.current_puzzle["password"])
        display_text = ""
        for i in range(max_length):
            if i < len(self.input_text):
                display_text += "*"  # 用星号隐藏密码
            else:
                display_text += "_"
        
        display_surface = font_large.render(display_text, True, WHITE)
        display_text_rect = display_surface.get_rect(center=display_rect.center)
        screen.blit(display_surface, display_text_rect)
        
        # 数字键盘
        for i in range(1, 10):
            row = (i - 1) // 3
            col = (i - 1) % 3
            x = panel_rect.left + 100 + col * 130
            y = panel_rect.top + 240 + row * 80
            
            num_rect = pygame.Rect(x, y, 100, 70)
            pygame.draw.rect(screen, (80, 80, 80), num_rect)
            pygame.draw.rect(screen, LIGHT_GRAY, num_rect, 2)
            
            num_text = font_large.render(str(i), True, WHITE)
            num_text_rect = num_text.get_rect(center=num_rect.center)
            screen.blit(num_text, num_text_rect)
        
        # 0键
        zero_rect = pygame.Rect(panel_rect.left + 230, panel_rect.top + 480, 100, 70)
        pygame.draw.rect(screen, (80, 80, 80), zero_rect)
        pygame.draw.rect(screen, LIGHT_GRAY, zero_rect, 2)
        zero_text = font_large.render("0", True, WHITE)
        zero_text_rect = zero_text.get_rect(center=zero_rect.center)
        screen.blit(zero_text, zero_text_rect)
        
        # 确认按钮
        confirm_rect = pygame.Rect(panel_rect.left + 350, panel_rect.top + 480, 140, 70)
        pygame.draw.rect(screen, DARK_BLUE, confirm_rect)
        pygame.draw.rect(screen, GOLD, confirm_rect, 2)
        confirm_text = font_medium.render("确认", True, WHITE)
        confirm_text_rect = confirm_text.get_rect(center=confirm_rect.center)
        screen.blit(confirm_text, confirm_text_rect)
        
        # 清除按钮
        clear_rect = pygame.Rect(panel_rect.left + 100, panel_rect.top + 560, 140, 40)
        pygame.draw.rect(screen, GRAY, clear_rect)
        pygame.draw.rect(screen, LIGHT_GRAY, clear_rect, 2)
        clear_text = font_small.render("清除", True, WHITE)
        clear_text_rect = clear_text.get_rect(center=clear_rect.center)
        screen.blit(clear_text, clear_text_rect)
        
        # 提示
        hint_text = font_small.render("使用数字键或点击按钮输入密码，按Enter确认", True, LIGHT_GRAY)
        hint_rect = hint_text.get_rect(centerx=panel_rect.centerx, bottom=panel_rect.bottom - 10)
        screen.blit(hint_text, hint_rect)
