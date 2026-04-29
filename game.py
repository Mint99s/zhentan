# -*- coding: utf-8 -*-
"""游戏核心类"""

import pygame
from config import *
from scenes import Scenes
from npc import NPCManager
from evidence import EvidenceManager
from inventory import Inventory
from reasoning import ReasoningPanel
from suspects import SuspectManager
from puzzles import PuzzleManager
from ui import UIManager
from endings import EndingManager

class Game:
    """游戏主类"""
    
    def __init__(self, screen, font_small, font_medium, font_large, font_title):
        """初始化游戏"""
        self.screen = screen
        self.font_small = font_small
        self.font_medium = font_medium
        self.font_large = font_large
        self.font_title = font_title
        
        # 游戏状态
        self.state = STATE_MENU
        self.previous_state = None
        self.current_scene = SCENE_ENTRANCE
        
        # 分数和进度
        self.score = 0
        self.collected_evidence = []
        self.talked_npcs = []
        self.solved_puzzles = []
        
        # 创建管理器
        self.ui_manager = UIManager(self)
        self.scenes = Scenes(self)
        self.npc_manager = NPCManager(self)
        self.evidence_manager = EvidenceManager(self)
        self.inventory = Inventory(self)
        self.reasoning_panel = ReasoningPanel(self)
        self.suspect_manager = SuspectManager(self)
        self.puzzle_manager = PuzzleManager(self)
        self.ending_manager = EndingManager(self)
        
        # 对话系统
        self.current_dialog = None
        self.dialog_text = ""
        self.dialog_index = 0
        self.dialog_complete = False
        
        # 按钮点击反馈
        self.click_effect = None
        self.click_effect_timer = 0
        
        # 加载初始数据
        self.load_initial_data()
    
    def load_initial_data(self):
        """加载初始数据"""
        # 加载场景
        self.scenes.load_scenes()
        
        # 加载NPC
        self.npc_manager.load_npcs()
        
        # 加载证据
        self.evidence_manager.load_evidence()
        
        # 加载嫌疑人
        self.suspect_manager.load_suspects()
        
        # 加载谜题
        self.puzzle_manager.load_puzzles()
    
    def handle_event(self, event):
        """处理事件"""
        # 追踪鼠标位置
        if event.type == pygame.MOUSEMOTION:
            self.ui_manager.update_mouse_pos(event.pos)
            self.inventory.update_mouse_pos(event.pos)
        
        # 通用事件处理
        if event.type == pygame.KEYDOWN:
            self.handle_key_event(event)
        
        # 按状态处理事件
        if self.state == STATE_MENU:
            self.ui_manager.handle_menu_event(event)
        elif self.state == STATE_PLAYING:
            self.handle_playing_event(event)
        elif self.state == STATE_DIALOG:
            self.handle_dialog_event(event)
        elif self.state == STATE_INVENTORY:
            self.inventory.handle_event(event)
        elif self.state == STATE_REASONING:
            self.reasoning_panel.handle_event(event)
        elif self.state == STATE_SUSPECT:
            self.suspect_manager.handle_event(event)
        elif self.state == STATE_PUZZLE:
            self.puzzle_manager.handle_event(event)
        elif self.state == STATE_ENDING:
            self.ending_manager.handle_event(event)
        elif self.state == STATE_CONCLUSION:
            self.ending_manager.handle_conclusion_event(event)
    
    def handle_key_event(self, event):
        """处理键盘事件"""
        if event.key == pygame.K_i:
            self.toggle_inventory()
        elif event.key == pygame.K_r:
            self.toggle_reasoning()
        elif event.key == pygame.K_s:
            self.toggle_suspects()
        elif event.key == pygame.K_ESCAPE:
            self.toggle_menu()
    
    def handle_playing_event(self, event):
        """处理游戏进行中的事件"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos
            self.scenes.handle_click(pos)
            self.npc_manager.handle_click(pos)
            self.evidence_manager.handle_click(pos)
            self.ui_manager.handle_playing_click(pos)
    
    def handle_dialog_event(self, event):
        """处理对话事件"""
        if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
            if self.dialog_complete:
                self.next_dialog()
            else:
                self.show_full_dialog()
    
    def toggle_inventory(self):
        """切换背包显示"""
        if self.state == STATE_INVENTORY:
            self.state = self.previous_state
            self.previous_state = None
        elif self.state == STATE_PLAYING:
            self.previous_state = self.state
            self.state = STATE_INVENTORY
    
    def toggle_reasoning(self):
        """切换推理面板"""
        if self.state == STATE_REASONING:
            self.state = self.previous_state
            self.previous_state = None
        elif self.state == STATE_PLAYING:
            self.previous_state = self.state
            self.state = STATE_REASONING
    
    def toggle_suspects(self):
        """切换嫌疑人分析"""
        if self.state == STATE_SUSPECT:
            self.state = self.previous_state
            self.previous_state = None
        elif self.state == STATE_PLAYING:
            self.previous_state = self.state
            self.state = STATE_SUSPECT
    
    def toggle_menu(self):
        """切换主菜单"""
        if self.state == STATE_MENU:
            self.state = STATE_PLAYING
        else:
            self.previous_state = self.state
            self.state = STATE_MENU
    
    def start_dialog(self, npc_id):
        """开始对话"""
        npc = self.npc_manager.get_npc(npc_id)
        if npc:
            self.current_dialog = npc
            self.dialog_index = 0
            self.dialog_text = ""
            self.dialog_complete = False
            self.state = STATE_DIALOG
            
            if npc_id not in self.talked_npcs:
                self.talked_npcs.append(npc_id)
                self.score += 5
    
    def next_dialog(self):
        """下一段对话"""
        if self.current_dialog:
            dialogues = self.current_dialog.get_dialogues()
            self.dialog_index += 1
            
            if self.dialog_index >= len(dialogues):
                self.end_dialog()
            else:
                self.dialog_text = ""
                self.dialog_complete = False
    
    def show_full_dialog(self):
        """显示完整对话"""
        if self.current_dialog:
            dialogues = self.current_dialog.get_dialogues()
            if self.dialog_index < len(dialogues):
                self.dialog_text = dialogues[self.dialog_index]
                self.dialog_complete = True
    
    def end_dialog(self):
        """结束对话"""
        self.current_dialog = None
        self.state = STATE_PLAYING
    
    def add_evidence(self, evidence_id):
        """添加证据"""
        evidence = self.evidence_manager.get_evidence(evidence_id)
        if evidence and evidence_id not in self.collected_evidence:
            self.collected_evidence.append(evidence_id)
            self.score += SCORE_PER_EVIDENCE
            # 显示获得证据的提示
            self.click_effect = f"获得证据：{evidence.name}"
            self.click_effect_timer = 60
    
    def start_puzzle(self, puzzle_id):
        """开始解谜"""
        self.puzzle_manager.set_current_puzzle(puzzle_id)
        self.previous_state = self.state
        self.state = STATE_PUZZLE
    
    def change_scene(self, scene_name):
        """切换场景"""
        if scene_name in [SCENE_ENTRANCE, SCENE_LIVING_ROOM, SCENE_STUDY, 
                          SCENE_BEDROOM, SCENE_KITCHEN]:
            self.current_scene = scene_name
    
    def check_ending(self):
        """检查是否可以进入结局"""
        # 检查是否收集了足够的证据和线索
        required_evidence = ["blood_knife", "love_letter", "insurance_policy", 
                            "broken_watch", "wine_glass", "secret_diary"]
        evidence_count = sum(1 for e in required_evidence if e in self.collected_evidence)
        
        if evidence_count >= 4 and len(self.talked_npcs) >= 3:
            return True
        return False
    
    def start_ending(self):
        """开始结局"""
        self.state = STATE_ENDING
    
    def update(self):
        """更新游戏状态"""
        if self.state == STATE_DIALOG and self.current_dialog:
            self.update_dialog_text()
        
        # 更新结局文本
        if self.state == STATE_ENDING:
            self.ending_manager.update()
        
        # 更新点击效果
        if self.click_effect_timer > 0:
            self.click_effect_timer -= 1
            if self.click_effect_timer <= 0:
                self.click_effect = None
    
    def update_dialog_text(self):
        """更新对话文字"""
        if self.current_dialog and not self.dialog_complete:
            dialogues = self.current_dialog.get_dialogues()
            if self.dialog_index < len(dialogues):
                full_text = dialogues[self.dialog_index]
                if len(self.dialog_text) < len(full_text):
                    self.dialog_text = full_text[:len(self.dialog_text) + 2]
                else:
                    self.dialog_complete = True
    
    def draw(self):
        """绘制游戏"""
        if self.state == STATE_MENU:
            self.ui_manager.draw_menu()
        elif self.state == STATE_PLAYING:
            self.draw_playing()
        elif self.state == STATE_DIALOG:
            self.draw_dialog()
        elif self.state == STATE_INVENTORY:
            self.inventory.draw()
        elif self.state == STATE_REASONING:
            self.reasoning_panel.draw()
        elif self.state == STATE_SUSPECT:
            self.suspect_manager.draw()
        elif self.state == STATE_PUZZLE:
            self.puzzle_manager.draw()
        elif self.state == STATE_ENDING:
            self.ending_manager.draw()
        elif self.state == STATE_CONCLUSION:
            self.ending_manager.draw_conclusion()
        
        # 绘制点击效果
        if self.click_effect:
            self.draw_click_effect()
    
    def draw_playing(self):
        """绘制游戏进行中的画面"""
        # 绘制场景
        self.scenes.draw(self.current_scene)
        
        # 绘制NPC
        self.npc_manager.draw(self.current_scene)
        
        # 绘制证据
        self.evidence_manager.draw(self.current_scene)
        
        # 绘制UI
        self.ui_manager.draw_playing_ui()
    
    def draw_dialog(self):
        """绘制对话"""
        # 先绘制场景
        self.draw_playing()
        
        # 绘制对话框
        if self.current_dialog:
            self.ui_manager.draw_dialog_box(
                self.current_dialog.name,
                self.dialog_text,
                self.dialog_complete
            )
    
    def draw_click_effect(self):
        """绘制点击效果"""
        text_surface = self.font_medium.render(self.click_effect, True, GOLD)
        text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        
        # 绘制背景
        bg_rect = pygame.Rect(text_rect.x - 20, text_rect.y - 10, 
                              text_rect.width + 40, text_rect.height + 20)
        pygame.draw.rect(self.screen, DARK_GRAY, bg_rect)
        pygame.draw.rect(self.screen, GOLD, bg_rect, 2)
        
        # 绘制文字
        self.screen.blit(text_surface, text_rect)
