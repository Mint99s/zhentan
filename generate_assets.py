# -*- coding: utf-8 -*-
"""素材生成脚本 - 自动生成游戏所需的PNG图片"""

import pygame
import os

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
RED = (255, 0, 0)
BROWN = (139, 69, 19)
GOLD = (255, 215, 0)
BLUE = (0, 0, 255)
PINK = (255, 192, 203)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)

def ensure_dir(directory):
    """确保目录存在"""
    if not os.path.exists(directory):
        os.makedirs(directory)

def draw_character(surface, color, name):
    """绘制角色头像"""
    width, height = surface.get_size()
    
    # 背景
    surface.fill((50, 50, 50))
    
    # 头部
    head_center = (width // 2, height // 3)
    head_radius = min(width, height) // 4
    pygame.draw.circle(surface, color, head_center, head_radius)
    pygame.draw.circle(surface, (30, 30, 30), head_center, head_radius, 2)
    
    # 眼睛
    eye_offset = head_radius // 3
    eye_size = head_radius // 5
    pygame.draw.circle(surface, WHITE, (head_center[0] - eye_offset, head_center[1]), eye_size)
    pygame.draw.circle(surface, WHITE, (head_center[0] + eye_offset, head_center[1]), eye_size)
    pygame.draw.circle(surface, BLACK, (head_center[0] - eye_offset, head_center[1]), eye_size // 2)
    pygame.draw.circle(surface, BLACK, (head_center[0] + eye_offset, head_center[1]), eye_size // 2)
    
    # 嘴巴
    mouth_rect = pygame.Rect(head_center[0] - head_radius//3, head_center[1] + head_radius//3, 
                              head_radius//1.5, head_radius//4)
    pygame.draw.arc(surface, (30, 30, 30), mouth_rect, 0.2, 2.9, 2)
    
    # 身体
    body_top = head_center[1] + head_radius
    body_rect = pygame.Rect(width//4, body_top, width//2, height - body_top - 10)
    pygame.draw.rect(surface, color, body_rect)
    pygame.draw.rect(surface, (30, 30, 30), body_rect, 2)

def draw_room(surface, room_type):
    """绘制房间背景"""
    width, height = surface.get_size()
    
    # 基础背景
    if room_type == "entrance":
        # 庄园入口 - 绿色调
        surface.fill((50, 80, 50))
        # 草地
        pygame.draw.rect(surface, (40, 100, 40), (0, height * 0.6, width, height * 0.4))
        # 大门
        door_rect = pygame.Rect(width//2 - 80, height * 0.2, 160, height * 0.4)
        pygame.draw.rect(surface, BROWN, door_rect)
        pygame.draw.rect(surface, (60, 40, 20), door_rect, 4)
        # 门把手
        pygame.draw.circle(surface, GOLD, (width//2 + 50, height * 0.45), 8)
        # 两边的墙
        pygame.draw.rect(surface, (80, 60, 40), (0, 0, width//4, height * 0.6))
        pygame.draw.rect(surface, (80, 60, 40), (width * 0.75, 0, width//4, height * 0.6))
        
    elif room_type == "living_room":
        # 客厅 - 棕色调
        surface.fill((80, 60, 40))
        # 地板
        pygame.draw.rect(surface, (100, 70, 40), (0, height * 0.7, width, height * 0.3))
        # 沙发
        sofa_rect = pygame.Rect(width * 0.1, height * 0.5, width * 0.3, height * 0.2)
        pygame.draw.rect(surface, (70, 40, 30), sofa_rect)
        pygame.draw.rect(surface, (50, 30, 20), sofa_rect, 3)
        # 茶几
        table_rect = pygame.Rect(width * 0.4, height * 0.55, width * 0.2, height * 0.1)
        pygame.draw.rect(surface, BROWN, table_rect)
        pygame.draw.rect(surface, (60, 40, 20), table_rect, 2)
        # 电视
        tv_rect = pygame.Rect(width * 0.6, height * 0.3, width * 0.3, height * 0.25)
        pygame.draw.rect(surface, BLACK, tv_rect)
        pygame.draw.rect(surface, GRAY, tv_rect, 3)
        
    elif room_type == "study":
        # 书房 - 深棕色调
        surface.fill((60, 40, 30))
        # 地板
        pygame.draw.rect(surface, (80, 50, 30), (0, height * 0.7, width, height * 0.3))
        # 书架
        shelf_rect = pygame.Rect(width * 0.05, height * 0.1, width * 0.25, height * 0.6)
        pygame.draw.rect(surface, BROWN, shelf_rect)
        pygame.draw.rect(surface, (50, 30, 20), shelf_rect, 4)
        # 书架分层
        for i in range(4):
            pygame.draw.line(surface, (50, 30, 20), 
                           (shelf_rect.left, shelf_rect.top + (i+1) * shelf_rect.height // 4),
                           (shelf_rect.right, shelf_rect.top + (i+1) * shelf_rect.height // 4), 3)
        # 书桌
        desk_rect = pygame.Rect(width * 0.35, height * 0.4, width * 0.3, height * 0.3)
        pygame.draw.rect(surface, BROWN, desk_rect)
        pygame.draw.rect(surface, (50, 30, 20), desk_rect, 3)
        # 椅子
        chair_rect = pygame.Rect(width * 0.45, height * 0.72, width * 0.1, height * 0.15)
        pygame.draw.rect(surface, (70, 50, 30), chair_rect)
        
    elif room_type == "bedroom":
        # 卧室 - 紫色调
        surface.fill((70, 50, 60))
        # 地板
        pygame.draw.rect(surface, (90, 70, 80), (0, height * 0.7, width, height * 0.3))
        # 床
        bed_rect = pygame.Rect(width * 0.1, height * 0.4, width * 0.4, height * 0.3)
        pygame.draw.rect(surface, (100, 70, 90), bed_rect)
        pygame.draw.rect(surface, (80, 50, 70), bed_rect, 4)
        # 枕头
        pillow_rect = pygame.Rect(width * 0.12, height * 0.42, width * 0.15, height * 0.1)
        pygame.draw.rect(surface, (120, 90, 110), pillow_rect)
        # 床头柜
        nightstand_rect = pygame.Rect(width * 0.55, height * 0.5, width * 0.15, height * 0.2)
        pygame.draw.rect(surface, BROWN, nightstand_rect)
        # 衣柜
        closet_rect = pygame.Rect(width * 0.75, height * 0.2, width * 0.2, height * 0.5)
        pygame.draw.rect(surface, (80, 60, 50), closet_rect)
        pygame.draw.rect(surface, (50, 40, 30), closet_rect, 3)
        
    elif room_type == "kitchen":
        # 厨房 - 木色调
        surface.fill((90, 90, 70))
        # 地板
        pygame.draw.rect(surface, (110, 100, 80), (0, height * 0.7, width, height * 0.3))
        # 橱柜
        cabinet_rect = pygame.Rect(width * 0.05, height * 0.1, width * 0.4, height * 0.25)
        pygame.draw.rect(surface, BROWN, cabinet_rect)
        pygame.draw.rect(surface, (60, 40, 20), cabinet_rect, 3)
        # 橱柜分隔
        for i in range(3):
            pygame.draw.line(surface, (60, 40, 20),
                           (cabinet_rect.left + (i+1) * cabinet_rect.width // 3, cabinet_rect.top),
                           (cabinet_rect.left + (i+1) * cabinet_rect.width // 3, cabinet_rect.bottom), 2)
        # 灶台
        stove_rect = pygame.Rect(width * 0.5, height * 0.35, width * 0.3, height * 0.15)
        pygame.draw.rect(surface, (40, 40, 40), stove_rect)
        pygame.draw.rect(surface, (20, 20, 20), stove_rect, 2)
        # 灶台旋钮
        for i in range(4):
            pygame.draw.circle(surface, GRAY, 
                              (stove_rect.left + 30 + i * 40, stove_rect.bottom - 15), 8)
        # 水槽
        sink_rect = pygame.Rect(width * 0.1, height * 0.45, width * 0.25, height * 0.12)
        pygame.draw.rect(surface, (60, 60, 60), sink_rect)
        pygame.draw.rect(surface, (40, 40, 40), sink_rect, 2)

def draw_evidence(surface, evidence_type):
    """绘制证据图标"""
    width, height = surface.get_size()
    center = (width // 2, height // 2)
    
    # 透明背景
    surface.fill((0, 0, 0, 0))
    
    if evidence_type == "knife":
        # 刀
        # 刀柄
        handle_rect = pygame.Rect(center[0] - 8, center[1] + 5, 16, 25)
        pygame.draw.rect(surface, BROWN, handle_rect)
        pygame.draw.rect(surface, (60, 40, 20), handle_rect, 1)
        # 刀刃
        blade_points = [
            (center[0], center[1] - 25),
            (center[0] - 10, center[1] + 5),
            (center[0] + 10, center[1] + 5)
        ]
        pygame.draw.polygon(surface, (180, 180, 180), blade_points)
        pygame.draw.polygon(surface, (100, 100, 100), blade_points, 1)
        # 血迹
        pygame.draw.circle(surface, RED, (center[0], center[1] - 10), 6)
        pygame.draw.circle(surface, (150, 0, 0), (center[0] - 5, center[1] - 5), 4)
        
    elif evidence_type == "letter":
        # 信/情书
        # 信封
        envelope_rect = pygame.Rect(center[0] - 20, center[1] - 15, 40, 30)
        pygame.draw.rect(surface, (240, 220, 180), envelope_rect)
        pygame.draw.rect(surface, (180, 160, 120), envelope_rect, 2)
        # 封口
        flap_points = [
            (center[0] - 20, center[1] - 15),
            (center[0], center[1] + 5),
            (center[0] + 20, center[1] - 15)
        ]
        pygame.draw.polygon(surface, (220, 200, 160), flap_points)
        pygame.draw.polygon(surface, (180, 160, 120), flap_points, 1)
        # 爱心封印
        pygame.draw.circle(surface, PINK, (center[0], center[1] - 5), 5)
        
    elif evidence_type == "policy":
        # 保险单
        # 纸张
        paper_rect = pygame.Rect(center[0] - 22, center[1] - 25, 44, 50)
        pygame.draw.rect(surface, (245, 245, 220), paper_rect)
        pygame.draw.rect(surface, (150, 150, 130), paper_rect, 2)
        # 标题
        pygame.draw.rect(surface, BLUE, (center[0] - 18, center[1] - 20, 36, 8))
        # 文字线条
        for i in range(4):
            pygame.draw.line(surface, GRAY, 
                           (center[0] - 15, center[1] - 5 + i * 10),
                           (center[0] + 15, center[1] - 5 + i * 10), 1)
        # 印章
        pygame.draw.circle(surface, RED, (center[0] + 12, center[1] + 15), 8, 2)
        
    elif evidence_type == "watch":
        # 手表
        # 表带
        pygame.draw.rect(surface, (60, 60, 60), (center[0] - 5, center[1] - 28, 10, 15))
        pygame.draw.rect(surface, (60, 60, 60), (center[0] - 5, center[1] + 13, 10, 15))
        # 表盘
        pygame.draw.circle(surface, (180, 160, 120), center, 20)
        pygame.draw.circle(surface, WHITE, center, 16)
        # 指针 - 指向9:45
        pygame.draw.line(surface, BLACK, center, (center[0] - 10, center[1]), 2)  # 时针
        pygame.draw.line(surface, BLACK, center, (center[0] + 12, center[1] + 8), 2)  # 分针
        # 裂痕
        pygame.draw.line(surface, (80, 80, 80), (center[0] - 15, center[1] - 10), 
                        (center[0] + 10, center[1] + 12), 1)
        
    elif evidence_type == "glass":
        # 酒杯
        # 杯脚
        pygame.draw.rect(surface, (200, 200, 200), (center[0] - 3, center[1], 6, 15))
        # 杯底
        pygame.draw.ellipse(surface, (180, 180, 180), 
                           (center[0] - 12, center[1] + 12, 24, 8))
        # 杯身
        glass_points = [
            (center[0] - 18, center[1] - 25),
            (center[0] - 10, center[1] + 2),
            (center[0] + 10, center[1] + 2),
            (center[0] + 18, center[1] - 25)
        ]
        pygame.draw.polygon(surface, (200, 50, 100, 150), glass_points)
        pygame.draw.polygon(surface, (180, 180, 180), glass_points, 1)
        # 口红印
        pygame.draw.arc(surface, PINK, 
                       (center[0] - 10, center[1] - 20, 20, 10), 0.2, 2.9, 2)
        
    elif evidence_type == "diary":
        # 日记
        # 封面
        cover_rect = pygame.Rect(center[0] - 18, center[1] - 22, 36, 44)
        pygame.draw.rect(surface, (80, 50, 30), cover_rect)
        pygame.draw.rect(surface, (50, 30, 20), cover_rect, 3)
        # 书脊
        pygame.draw.rect(surface, (60, 40, 20), (center[0] - 18, center[1] - 22, 6, 44))
        # 锁
        pygame.draw.rect(surface, GOLD, (center[0] - 4, center[1] - 5, 8, 12))
        pygame.draw.circle(surface, BLACK, (center[0], center[1]), 2)

def generate_assets():
    """生成所有游戏素材"""
    pygame.init()
    
    # 创建必要的目录
    ensure_dir("assets/characters")
    ensure_dir("assets/rooms")
    ensure_dir("assets/evidence")
    
    # 生成角色素材
    print("生成角色素材...")
    characters = [
        ("butler", GRAY, "老王"),
        ("wife", PINK, "张美丽"),
        ("son", BLUE, "李明"),
        ("secretary", CYAN, "赵晓"),
        ("cook", ORANGE, "陈妈")
    ]
    
    for char_name, color, display_name in characters:
        surface = pygame.Surface((80, 120), pygame.SRCALPHA)
        draw_character(surface, color, display_name)
        pygame.image.save(surface, f"assets/characters/{char_name}.png")
        print(f"  已生成: {char_name}.png")
    
    # 生成场景素材
    print("\n生成场景素材...")
    rooms = ["entrance", "living_room", "study", "bedroom", "kitchen"]
    
    for room in rooms:
        surface = pygame.Surface((1200, 700))
        draw_room(surface, room)
        pygame.image.save(surface, f"assets/rooms/{room}.png")
        print(f"  已生成: {room}.png")
    
    # 生成证据素材
    print("\n生成证据素材...")
    evidence_types = [
        ("knife", "blood_knife"),
        ("letter", "love_letter"),
        ("policy", "insurance_policy"),
        ("watch", "broken_watch"),
        ("glass", "wine_glass"),
        ("diary", "secret_diary")
    ]
    
    for draw_type, save_name in evidence_types:
        surface = pygame.Surface((60, 60), pygame.SRCALPHA)
        draw_evidence(surface, draw_type)
        pygame.image.save(surface, f"assets/evidence/{save_name.split('_')[-1]}.png")
        # 同时保存完整名称
        pygame.image.save(surface, f"assets/evidence/{save_name}.png")
        print(f"  已生成: {save_name}.png")
    
    print("\n所有素材生成完成！")
    pygame.quit()

if __name__ == "__main__":
    generate_assets()
