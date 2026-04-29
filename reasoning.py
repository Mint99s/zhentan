# -*- coding: utf-8 -*-
"""逻辑推理面板"""

import pygame
from config import *

class ReasoningPanel:
    """推理面板类"""
    
    def __init__(self, game):
        self.game = game
        self.selected_clues = []
        self.max_clues = 3
        self.reasoning_complete = False
        self.current_deduction = None
        self.deductions = []
        
        # 推理组合
        self.deduction_combinations = [
            {
                "required": ["insurance_policy", "love_letter"],
                "deduction": "张美丽有强烈的作案动机。巨额保险的受益人是她，而且她似乎有婚外情。",
                "points": 15
            },
            {
                "required": ["broken_watch", "secret_diary"],
                "deduction": "案发时间应该是晚上9点45分左右。死者似乎在日记中提到了某些秘密。",
                "points": 10
            },
            {
                "required": ["blood_knife", "wine_glass"],
                "deduction": "凶器可能是那把带血的刀，但酒杯中的粉末表明可能还有其他手段。",
                "points": 10
            },
            {
                "required": ["love_letter", "secret_diary"],
                "deduction": "死者似乎发现了妻子的秘密，这可能引发了致命的冲突。",
                "points": 15
            }
        ]
    
    def handle_event(self, event):
        """处理事件"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos
            
            # 检查关闭按钮
            close_rect = pygame.Rect(SCREEN_WIDTH - 60, 20, 40, 40)
            if close_rect.collidepoint(pos):
                self.game.toggle_reasoning()
                return
            
            # 检查线索选择
            collected = self.game.evidence_manager.get_collected_evidence()
            start_y = 120
            
            for i, evidence in enumerate(collected):
                x = 100 + (i % 3) * 350
                y = start_y + (i // 3) * 80
                
                item_rect = pygame.Rect(x, y, 300, 60)
                if item_rect.collidepoint(pos):
                    self.toggle_clue(evidence.evidence_id)
                    return
            
            # 检查推理按钮
            reason_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 500, 200, 50)
            if reason_rect.collidepoint(pos):
                self.try_deduction()
                return
            
            # 检查重置按钮
            reset_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 570, 200, 50)
            if reset_rect.collidepoint(pos):
                self.reset_clues()
                return
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE or event.key == pygame.K_r:
                self.game.toggle_reasoning()
    
    def toggle_clue(self, clue_id):
        """切换线索选择"""
        if clue_id in self.selected_clues:
            self.selected_clues.remove(clue_id)
        elif len(self.selected_clues) < self.max_clues:
            self.selected_clues.append(clue_id)
    
    def try_deduction(self):
        """尝试推理"""
        if len(self.selected_clues) < 2:
            self.current_deduction = "请至少选择两个线索进行推理。"
            return
        
        # 检查是否匹配已知组合
        found_deduction = False
        for combo in self.deduction_combinations:
            required = set(combo["required"])
            selected = set(self.selected_clues)
            if required.issubset(selected):
                self.current_deduction = combo["deduction"]
                if combo["deduction"] not in self.deductions:
                    self.deductions.append(combo["deduction"])
                    self.game.score += combo["points"]
                found_deduction = True
                break
        
        if not found_deduction:
            self.current_deduction = "这些线索之间似乎没有直接关联...也许应该尝试其他组合。"
    
    def reset_clues(self):
        """重置选择的线索"""
        self.selected_clues = []
        self.current_deduction = None
    
    def draw(self):
        """绘制推理面板"""
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_large = self.game.font_large
        font_small = self.game.font_small
        
        # 绘制半透明背景
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(overlay, (0, 0, 0, 200), (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        screen.blit(overlay, (0, 0))
        
        # 绘制主面板
        panel_rect = pygame.Rect(50, 50, SCREEN_WIDTH - 100, SCREEN_HEIGHT - 100)
        pygame.draw.rect(screen, DARK_GRAY, panel_rect)
        pygame.draw.rect(screen, GOLD, panel_rect, 3)
        
        # 标题
        title_text = font_large.render("逻辑推理", True, GOLD)
        title_rect = title_text.get_rect(centerx=panel_rect.centerx, top=panel_rect.top + 20)
        screen.blit(title_text, title_rect)
        
        # 关闭按钮
        close_rect = pygame.Rect(SCREEN_WIDTH - 60, 20, 40, 40)
        pygame.draw.rect(screen, RED, close_rect)
        close_text = font_medium.render("×", True, WHITE)
        close_text_rect = close_text.get_rect(center=close_rect.center)
        screen.blit(close_text, close_text_rect)
        
        # 提示文字
        hint_text = font_small.render("选择2-3个线索进行组合推理", True, LIGHT_GRAY)
        hint_rect = hint_text.get_rect(centerx=panel_rect.centerx, top=panel_rect.top + 80)
        screen.blit(hint_text, hint_rect)
        
        # 已选择的线索显示
        selected_text = font_medium.render(f"已选择: {len(self.selected_clues)}/{self.max_clues}", True, WHITE)
        selected_rect = selected_text.get_rect(x=panel_rect.left + 30, top=panel_rect.top + 110)
        screen.blit(selected_text, selected_rect)
        
        # 绘制可用线索
        collected = self.game.evidence_manager.get_collected_evidence()
        
        if not collected:
            empty_text = font_medium.render("暂无收集的线索，请先探索场景。", True, LIGHT_GRAY)
            empty_rect = empty_text.get_rect(center=panel_rect.center)
            screen.blit(empty_text, empty_rect)
        else:
            start_y = 150
            
            for i, evidence in enumerate(collected):
                x = 100 + (i % 3) * 350
                y = start_y + (i // 3) * 80
                
                # 检查是否已选中
                is_selected = evidence.evidence_id in self.selected_clues
                
                # 绘制线索项
                item_rect = pygame.Rect(x, y, 300, 60)
                
                if is_selected:
                    pygame.draw.rect(screen, (100, 100, 60), item_rect)
                    pygame.draw.rect(screen, GOLD, item_rect, 3)
                else:
                    pygame.draw.rect(screen, (80, 80, 80), item_rect)
                    pygame.draw.rect(screen, LIGHT_GRAY, item_rect, 2)
                
                # 绘制名称
                name_text = font_medium.render(evidence.name, True, WHITE)
                name_rect = name_text.get_rect(center=item_rect.center)
                screen.blit(name_text, name_rect)
        
        # 推理按钮
        reason_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 500, 200, 50)
        pygame.draw.rect(screen, DARK_BLUE, reason_rect)
        pygame.draw.rect(screen, GOLD, reason_rect, 2)
        reason_text = font_medium.render("组合推理", True, WHITE)
        reason_text_rect = reason_text.get_rect(center=reason_rect.center)
        screen.blit(reason_text, reason_text_rect)
        
        # 重置按钮
        reset_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 570, 200, 50)
        pygame.draw.rect(screen, GRAY, reset_rect)
        pygame.draw.rect(screen, LIGHT_GRAY, reset_rect, 2)
        reset_text = font_medium.render("重置选择", True, WHITE)
        reset_text_rect = reset_text.get_rect(center=reset_rect.center)
        screen.blit(reset_text, reset_text_rect)
        
        # 绘制推理结果
        if self.current_deduction:
            result_rect = pygame.Rect(100, 640, SCREEN_WIDTH - 200, 100)
            pygame.draw.rect(screen, (60, 60, 60), result_rect)
            pygame.draw.rect(screen, GOLD, result_rect, 2)
            
            # 推理结果标题
            result_title = font_medium.render("推理结果:", True, GOLD)
            result_title_rect = result_title.get_rect(topleft=(result_rect.left + 10, result_rect.top + 10))
            screen.blit(result_title, result_title_rect)
            
            # 多行结果文本
            words = self.current_deduction.split()
            lines = []
            current_line = ""
            
            for word in words:
                test_line = current_line + (" " if current_line else "") + word
                test_surface = font_small.render(test_line, True, WHITE)
                if test_surface.get_width() > result_rect.width - 40:
                    if current_line:
                        lines.append(current_line)
                    current_line = word
                else:
                    current_line = test_line
            
            if current_line:
                lines.append(current_line)
            
            for i, line in enumerate(lines):
                line_text = font_small.render(line, True, WHITE)
                line_rect = line_text.get_rect(topleft=(result_rect.left + 10, result_rect.top + 45 + i * 22))
                screen.blit(line_text, line_rect)
        
        # 已完成的推理
        if self.deductions:
            completed_text = font_small.render(f"已完成推理: {len(self.deductions)}", True, LIGHT_GRAY)
            completed_rect = completed_text.get_rect(bottomright=(panel_rect.right - 20, panel_rect.bottom - 20))
            screen.blit(completed_text, completed_rect)
