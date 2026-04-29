# -*- coding: utf-8 -*-
"""UI系统 - 写实风格"""

import pygame
from config import *


def draw_gradient_rect(surface, rect, start_color, end_color, vertical=True):
    """绘制渐变矩形"""
    if vertical:
        for y in range(rect.y, rect.y + rect.height):
            ratio = (y - rect.y) / rect.height
            color = tuple(int(start_color[i] + (end_color[i] - start_color[i]) * ratio) 
                         for i in range(3))
            pygame.draw.line(surface, color, (rect.x, y), (rect.x + rect.width, y))
    else:
        for x in range(rect.x, rect.x + rect.width):
            ratio = (x - rect.x) / rect.width
            color = tuple(int(start_color[i] + (end_color[i] - start_color[i]) * ratio) 
                         for i in range(3))
            pygame.draw.line(surface, color, (x, rect.y), (x, rect.y + rect.height))


def draw_rounded_rect(surface, rect, color, radius=10):
    """绘制圆角矩形"""
    pygame.draw.rect(surface, color, rect.inflate(-radius * 2, 0))
    pygame.draw.rect(surface, color, rect.inflate(0, -radius * 2))
    
    pygame.draw.circle(surface, color, (rect.x + radius, rect.y + radius), radius)
    pygame.draw.circle(surface, color, (rect.x + rect.width - radius, rect.y + radius), radius)
    pygame.draw.circle(surface, color, (rect.x + radius, rect.y + rect.height - radius), radius)
    pygame.draw.circle(surface, color, (rect.x + rect.width - radius, rect.y + rect.height - radius), radius)


def draw_decorative_border(surface, rect, border_color, inner_color=None):
    """绘制装饰性边框"""
    if inner_color:
        pygame.draw.rect(surface, inner_color, rect.inflate(-4, -4))
    
    pygame.draw.rect(surface, border_color, rect, 2)
    
    corner_size = 12
    corners = [
        (rect.topleft, (1, 1)),
        (rect.topright, (-1, 1)),
        (rect.bottomleft, (1, -1)),
        (rect.bottomright, (-1, -1))
    ]
    
    for corner, (dx, dy) in corners:
        end_x = corner[0] + dx * corner_size
        end_y = corner[1] + dy * corner_size
        pygame.draw.line(surface, border_color, corner, (end_x, corner[1]), 3)
        pygame.draw.line(surface, border_color, corner, (corner[0], end_y), 3)


def draw_panel(surface, rect, title_text=None, font=None):
    """绘制精美的面板"""
    inner_rect = rect.inflate(-4, -4)
    draw_gradient_rect(surface, inner_rect, PANEL_DARK, CHARCOAL, vertical=True)
    
    draw_decorative_border(surface, rect, PANEL_BORDER, None)
    
    if title_text and font:
        title_surface = font.render(title_text, True, TEXT_HIGHLIGHT)
        title_bg_rect = pygame.Rect(rect.x, rect.y, rect.width, 40)
        draw_gradient_rect(surface, title_bg_rect, MAHOGANY, DARK_BROWN, vertical=True)
        pygame.draw.line(surface, PANEL_BORDER, (rect.x, rect.y + 40), 
                        (rect.x + rect.width, rect.y + 40), 2)
        
        text_rect = title_surface.get_rect(center=title_bg_rect.center)
        surface.blit(title_surface, text_rect)


def draw_button(surface, rect, text, font, is_hover=False, is_press=False):
    """绘制精美的按钮"""
    if is_press:
        top_color = BUTTON_PRESS
        bottom_color = (40, 45, 50)
    elif is_hover:
        top_color = BUTTON_HOVER
        bottom_color = BUTTON_NORMAL
    else:
        top_color = BUTTON_NORMAL
        bottom_color = (50, 55, 60)
    
    draw_gradient_rect(surface, rect, top_color, bottom_color, vertical=True)
    
    pygame.draw.rect(surface, BUTTON_BORDER, rect, 2)
    
    highlight_rect = pygame.Rect(rect.x + 2, rect.y + 2, rect.width - 4, 2)
    pygame.draw.rect(surface, (150, 140, 120), highlight_rect)
    
    text_surface = font.render(text, True, TEXT_NORMAL)
    text_rect = text_surface.get_rect(center=rect.center)
    surface.blit(text_surface, text_rect)


class UIManager:
    """UI管理器"""
    
    def __init__(self, game):
        self.game = game
        self.buttons = {}
        self.mouse_pos = (0, 0)
    
    def update_mouse_pos(self, pos):
        """更新鼠标位置"""
        self.mouse_pos = pos
    
    def handle_menu_event(self, event):
        """处理菜单事件"""
        if event.type == pygame.MOUSEMOTION:
            self.update_mouse_pos(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos
            
            start_rect = pygame.Rect(SCREEN_WIDTH // 2 - 180, 420, 360, 70)
            if start_rect.collidepoint(pos):
                self.game.state = STATE_PLAYING
                return
            
            quit_rect = pygame.Rect(SCREEN_WIDTH // 2 - 180, 520, 360, 70)
            if quit_rect.collidepoint(pos):
                pygame.event.post(pygame.event.Event(pygame.QUIT))
                return
    
    def handle_playing_click(self, pos):
        """处理游戏进行中的点击"""
        inv_rect = pygame.Rect(SCREEN_WIDTH - 230, SCREEN_HEIGHT - 85, 110, 55)
        if inv_rect.collidepoint(pos):
            self.game.toggle_inventory()
            return
        
        reason_rect = pygame.Rect(SCREEN_WIDTH - 115, SCREEN_HEIGHT - 85, 110, 55)
        if reason_rect.collidepoint(pos):
            self.game.toggle_reasoning()
            return
        
        suspect_rect = pygame.Rect(SCREEN_WIDTH - 345, SCREEN_HEIGHT - 85, 110, 55)
        if suspect_rect.collidepoint(pos):
            self.game.toggle_suspects()
            return
    
    def draw_menu(self):
        """绘制主菜单 - 写实风格"""
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_large = self.game.font_large
        font_title = self.game.font_title
        
        bg_rect = pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT)
        draw_gradient_rect(screen, bg_rect, DEEP_BLUE, CHARCOAL, vertical=True)
        
        for i in range(0, SCREEN_HEIGHT, 40):
            alpha = 30 if (i // 40) % 2 == 0 else 15
            line_surface = pygame.Surface((SCREEN_WIDTH, 2), pygame.SRCALPHA)
            line_surface.fill((100, 80, 50, alpha))
            screen.blit(line_surface, (0, i))
        
        vignette = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        for i in range(200):
            alpha = int(3 * (i / 200))
            pygame.draw.rect(vignette, (0, 0, 0, alpha), 
                           (i, i, SCREEN_WIDTH - i * 2, SCREEN_HEIGHT - i * 2), 1)
        screen.blit(vignette, (0, 0))
        
        title_shadow = font_title.render("侦探推理", True, (30, 25, 15))
        shadow_rect = title_shadow.get_rect(centerx=SCREEN_WIDTH // 2 + 3, top=153)
        screen.blit(title_shadow, shadow_rect)
        
        title_text = font_title.render("侦探推理", True, GOLD)
        title_rect = title_text.get_rect(centerx=SCREEN_WIDTH // 2, top=150)
        screen.blit(title_text, title_rect)
        
        subtitle_shadow = font_large.render("午夜庄园谋杀案", True, (40, 35, 25))
        subtitle_shadow_rect = subtitle_shadow.get_rect(centerx=SCREEN_WIDTH // 2 + 2, top=233)
        screen.blit(subtitle_shadow, subtitle_shadow_rect)
        
        subtitle_text = font_large.render("午夜庄园谋杀案", True, TEXT_NORMAL)
        subtitle_rect = subtitle_text.get_rect(centerx=SCREEN_WIDTH // 2, top=230)
        screen.blit(subtitle_text, subtitle_rect)
        
        line_start = SCREEN_WIDTH // 2 - 200
        line_end = SCREEN_WIDTH // 2 + 200
        pygame.draw.line(screen, BRASS, (line_start, 300), (line_end, 300), 2)
        
        start_rect = pygame.Rect(SCREEN_WIDTH // 2 - 180, 420, 360, 70)
        is_hover = start_rect.collidepoint(self.mouse_pos)
        draw_button(screen, start_rect, "开始调查", font_large, is_hover=is_hover)
        
        quit_rect = pygame.Rect(SCREEN_WIDTH // 2 - 180, 520, 360, 70)
        is_hover_quit = quit_rect.collidepoint(self.mouse_pos)
        draw_button(screen, quit_rect, "退出游戏", font_large, is_hover=is_hover_quit)
        
        hint_text = font_medium.render("鼠标点击探索场景，收集线索", True, TEXT_DARK)
        hint_rect = hint_text.get_rect(centerx=SCREEN_WIDTH // 2, bottom=SCREEN_HEIGHT - 40)
        screen.blit(hint_text, hint_rect)
    
    def draw_playing_ui(self):
        """绘制游戏进行中的UI - 写实风格"""
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_small = self.game.font_small
        
        bottom_bar = pygame.Rect(0, SCREEN_HEIGHT - 100, SCREEN_WIDTH, 100)
        draw_gradient_rect(screen, bottom_bar, DARK_BROWN, MAHOGANY, vertical=False)
        
        pygame.draw.line(screen, BRASS, (0, SCREEN_HEIGHT - 100), 
                        (SCREEN_WIDTH, SCREEN_HEIGHT - 100), 3)
        
        inner_bar = pygame.Rect(10, SCREEN_HEIGHT - 90, SCREEN_WIDTH - 20, 80)
        draw_decorative_border(screen, inner_bar, BRASS)
        
        status_rect = pygame.Rect(20, SCREEN_HEIGHT - 85, 200, 70)
        draw_gradient_rect(screen, status_rect, (40, 35, 30), (30, 25, 20), vertical=True)
        
        score_text = font_medium.render(f"调查进度: {self.game.score}分", True, TEXT_HIGHLIGHT)
        score_rect = score_text.get_rect(topleft=(30, SCREEN_HEIGHT - 78))
        screen.blit(score_text, score_rect)
        
        evidence_text = font_small.render(f"证据: {len(self.game.collected_evidence)}/6", True, TEXT_NORMAL)
        evidence_rect = evidence_text.get_rect(topleft=(30, SCREEN_HEIGHT - 50))
        screen.blit(evidence_text, evidence_rect)
        
        npc_text = font_small.render(f"询问: {len(self.game.talked_npcs)}/5", True, TEXT_NORMAL)
        npc_rect = npc_text.get_rect(topleft=(130, SCREEN_HEIGHT - 50))
        screen.blit(npc_text, npc_rect)
        
        progress_total = 100
        progress_current = min(self.game.score, progress_total)
        progress_rect = pygame.Rect(30, SCREEN_HEIGHT - 32, 180, 12)
        pygame.draw.rect(screen, (40, 35, 30), progress_rect)
        
        if progress_total > 0:
            fill_width = int((progress_current / progress_total) * progress_rect.width)
            fill_rect = pygame.Rect(progress_rect.x, progress_rect.y, fill_width, progress_rect.height)
            draw_gradient_rect(screen, fill_rect, GOLD, BRASS, vertical=False)
        
        pygame.draw.rect(screen, BRASS, progress_rect, 1)
        
        suspect_rect = pygame.Rect(SCREEN_WIDTH - 345, SCREEN_HEIGHT - 85, 110, 55)
        is_hover_suspect = suspect_rect.collidepoint(self.mouse_pos)
        draw_button(screen, suspect_rect, "嫌疑人[S]", font_small, is_hover=is_hover_suspect)
        
        inv_rect = pygame.Rect(SCREEN_WIDTH - 230, SCREEN_HEIGHT - 85, 110, 55)
        is_hover_inv = inv_rect.collidepoint(self.mouse_pos)
        draw_button(screen, inv_rect, "背包[I]", font_small, is_hover=is_hover_inv)
        
        reason_rect = pygame.Rect(SCREEN_WIDTH - 115, SCREEN_HEIGHT - 85, 110, 55)
        is_hover_reason = reason_rect.collidepoint(self.mouse_pos)
        draw_button(screen, reason_rect, "推理[R]", font_small, is_hover=is_hover_reason)
        
        hint_text = font_small.render("I-背包 R-推理 S-嫌疑人 ESC-菜单", True, TEXT_DARK)
        hint_rect = hint_text.get_rect(centerx=SCREEN_WIDTH // 2, bottom=SCREEN_HEIGHT - 12)
        screen.blit(hint_text, hint_rect)
        
        if self.game.check_ending():
            notice_rect = pygame.Rect(SCREEN_WIDTH // 2 - 180, SCREEN_HEIGHT - 98, 360, 25)
            draw_gradient_rect(screen, notice_rect, WINE_RED, BURGUNDY, vertical=True)
            pygame.draw.rect(screen, GOLD, notice_rect, 1)
            
            ending_hint = font_small.render("已收集足够证据，可以指认真凶！", True, TEXT_HIGHLIGHT)
            ending_hint_rect = ending_hint.get_rect(center=notice_rect.center)
            screen.blit(ending_hint, ending_hint_rect)
    
    def draw_dialog_box(self, speaker_name, text, is_complete):
        """绘制对话框 - 写实风格"""
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_small = self.game.font_small
        
        dialog_rect = pygame.Rect(40, SCREEN_HEIGHT - 260, SCREEN_WIDTH - 80, 210)
        
        draw_gradient_rect(screen, dialog_rect, (35, 30, 25), (25, 20, 15), vertical=True)
        
        draw_decorative_border(screen, dialog_rect, BRASS)
        
        name_bg_rect = pygame.Rect(dialog_rect.x + 20, dialog_rect.y + 15, 200, 35)
        draw_gradient_rect(screen, name_bg_rect, MAHOGANY, DARK_BROWN, vertical=True)
        pygame.draw.rect(screen, BRASS, name_bg_rect, 1)
        
        name_text = font_medium.render(f"{speaker_name}", True, TEXT_HIGHLIGHT)
        name_rect = name_text.get_rect(center=name_bg_rect.center)
        screen.blit(name_text, name_rect)
        
        if text:
            text_area_rect = pygame.Rect(dialog_rect.x + 30, dialog_rect.y + 60, 
                                         dialog_rect.width - 60, dialog_rect.height - 90)
            
            words = text.split()
            lines = []
            current_line = ""
            
            for word in words:
                test_line = current_line + (" " if current_line else "") + word
                test_surface = font_medium.render(test_line, True, WHITE)
                if test_surface.get_width() > text_area_rect.width:
                    if current_line:
                        lines.append(current_line)
                    current_line = word
                else:
                    current_line = test_line
            
            if current_line:
                lines.append(current_line)
            
            max_lines = 4
            display_lines = lines[-max_lines:] if len(lines) > max_lines else lines
            
            for i, line in enumerate(display_lines):
                line_text = font_medium.render(line, True, TEXT_NORMAL)
                line_rect = line_text.get_rect(topleft=(text_area_rect.x, text_area_rect.y + i * 32))
                screen.blit(line_text, line_rect)
        
        if is_complete:
            continue_rect = pygame.Rect(dialog_rect.right - 180, dialog_rect.bottom - 35, 170, 28)
            pygame.draw.rect(screen, (40, 35, 30), continue_rect)
            pygame.draw.rect(screen, BRASS, continue_rect, 1)
            
            hint_text = font_small.render("点击或按任意键继续...", True, TEXT_DARK)
            hint_rect = hint_text.get_rect(center=continue_rect.center)
            screen.blit(hint_text, hint_rect)
