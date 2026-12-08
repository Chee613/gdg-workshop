import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Polygon, Circle, Rectangle, Arc
import numpy as np

def create_enhanced_floor_plan():
    # 2400 x 1650 ultra-crisp architectural rendering (16x11 inches @ 150 DPI)
    width, height = 16, 11
    dpi = 150
    
    fig, ax = plt.subplots(figsize=(width, height), dpi=dpi)
    ax.set_xlim(0, 1600)
    ax.set_ylim(1100, 0) # Inverted Y so top is 0
    ax.axis('off')
    
    fig.patch.set_facecolor('#ffffff')
    ax.set_facecolor('#ffffff')
    
    # Modern Color Palette
    c_wall = '#0f172a'         # Slate 900 (Deep structural navy)
    c_door = '#2563eb'         # Royal Blue
    c_stage = '#e0f2fe'        # Soft blue platform
    c_stage_stroke = '#0284c7'
    c_arrow = '#10b981'
    
    font_main = 'sans-serif'
    
    # =========================================================================
    # 1. HEADER & METADATA TITLE BLOCK
    # =========================================================================
    header_box = FancyBboxPatch((70, 25), 1460, 95, boxstyle="round,pad=0,rounding_size=12",
                                facecolor='#f8fafc', edgecolor='#e2e8f0', linewidth=1.2, zorder=1)
    ax.add_patch(header_box)
    
    accent_bar = FancyBboxPatch((90, 38), 6, 68, boxstyle="round,pad=0,rounding_size=3",
                                facecolor='#1a73e8', edgecolor='none', zorder=2)
    ax.add_patch(accent_bar)
    
    # Main Title & Subtitle
    ax.text(115, 62, 'EVENT FLOOR PLAN — BK1, BLOCK A, FCSIT',
            fontsize=21, fontweight='bold', fontfamily=font_main, color='#0f172a', va='center')
    ax.text(115, 90, 'Bilik Kuliah 1 • Faculty of Computer Science & Information Technology • Universiti Malaya',
            fontsize=12, fontfamily=font_main, color='#475569', va='center')
    
    # Metadata Chips
    def draw_chip(x, y, text, bg='#e2e8f0', fg='#334155'):
        w_chip = len(text) * 8.4 + 26
        chip = FancyBboxPatch((x, y), w_chip, 28, boxstyle="round,pad=0,rounding_size=6",
                              facecolor=bg, edgecolor='none', zorder=2)
        ax.add_patch(chip)
        ax.text(x + w_chip/2, y + 14, text, fontsize=9.5, fontweight='bold',
                fontfamily=font_main, color=fg, ha='center', va='center', zorder=3)
        return x + w_chip + 12
    
    chip_x = 1010
    chip_x = draw_chip(chip_x, 58, 'Capacity: ~60 Pax', bg='#dbeafe', fg='#1d4ed8')
    chip_x = draw_chip(chip_x, 58, 'GDG on Campus × REC', bg='#fef3c7', fg='#b45309')
    
    # =========================================================================
    # 2. STRUCTURAL ROOM BOUNDARY & WALLS
    # =========================================================================
    rx1, rx2 = 140, 1480   # Width = 1340 px
    ry1, ry2 = 160, 980    # Height = 820 px
    wall_thick = 8
    
    room_outer = patches.Rectangle((rx1, ry1), rx2 - rx1, ry2 - ry1,
                                   linewidth=wall_thick, edgecolor=c_wall, facecolor='#ffffff', zorder=2)
    ax.add_patch(room_outer)
    
    # Architectural Grid lines
    for gx in range(rx1 + 60, rx2, 60):
        ax.plot([gx, gx], [ry1, ry2], color='#f1f5f9', linewidth=0.8, linestyle=':', zorder=1)
    for gy in range(ry1 + 60, ry2, 60):
        ax.plot([rx1, rx2], [gy, gy], color='#f1f5f9', linewidth=0.8, linestyle=':', zorder=1)

    # =========================================================================
    # 3. DOORS & ENTRANCES (Positioned cleanly without overlapping text)
    # =========================================================================
    # Front Entrance (Left Wall between Technical and Registration Table)
    fe_y = 415
    fe_h = 80
    ax.add_patch(patches.Rectangle((rx1 - 6, fe_y - 2), 12, fe_h + 4, facecolor='#ffffff', edgecolor='none', zorder=3))
    ax.add_patch(patches.Rectangle((rx1 - 6, fe_y - 2), 12, 6, facecolor=c_wall, edgecolor='none', zorder=4))
    ax.add_patch(patches.Rectangle((rx1 - 6, fe_y + fe_h - 4), 12, 6, facecolor=c_wall, edgecolor='none', zorder=4))
    ax.add_patch(patches.Polygon([(rx1, fe_y), (rx1 + fe_h * 0.707, fe_y + fe_h * 0.707)],
                                linewidth=2.5, edgecolor=c_door, zorder=4))
    ax.add_patch(Arc((rx1, fe_y), fe_h * 1.414, fe_h * 1.414, angle=0, theta1=0, theta2=45,
                     color=c_door, linestyle='--', linewidth=1.2, zorder=3))
    
    fe_badge = FancyBboxPatch((rx1 - 110, fe_y + fe_h/2 - 16), 100, 32, boxstyle="round,pad=0,rounding_size=6",
                              facecolor='#1e293b', edgecolor='#334155', linewidth=1, zorder=5)
    ax.add_patch(fe_badge)
    ax.text(rx1 - 60, fe_y + fe_h/2, 'FRONT DOOR', fontsize=9, fontweight='bold', fontfamily=font_main,
            color='#ffffff', ha='center', va='center', zorder=6)
    ax.text(rx1 + 25, fe_y - 12, 'Primary Entrance', fontsize=8.5, fontweight='bold', fontfamily=font_main,
            color='#059669', zorder=5)

    # Back Entrance (Bottom Wall)
    be_x = 380
    be_w = 90
    ax.add_patch(patches.Rectangle((be_x - 2, ry2 - 6), be_w + 4, 12, facecolor='#ffffff', edgecolor='none', zorder=3))
    ax.add_patch(patches.Rectangle((be_x - 2, ry2 - 6), 6, 12, facecolor=c_wall, edgecolor='none', zorder=4))
    ax.add_patch(patches.Rectangle((be_x + be_w - 4, ry2 - 6), 6, 12, facecolor=c_wall, edgecolor='none', zorder=4))
    ax.add_patch(patches.Polygon([(be_x, ry2), (be_x + be_w * 0.707, ry2 - be_w * 0.707)],
                                linewidth=2.5, edgecolor=c_door, zorder=4))
    ax.add_patch(Arc((be_x, ry2), be_w * 1.414, be_w * 1.414, angle=0, theta1=315, theta2=360,
                     color=c_door, linestyle='--', linewidth=1.2, zorder=3))
    be_badge = FancyBboxPatch((be_x + be_w/2 - 65, ry2 + 10), 130, 32, boxstyle="round,pad=0,rounding_size=6",
                              facecolor='#1e293b', edgecolor='#334155', linewidth=1, zorder=5)
    ax.add_patch(be_badge)
    ax.text(be_x + be_w/2, ry2 + 26, 'BACK ENTRANCE', fontsize=9.5, fontweight='bold', fontfamily=font_main,
            color='#ffffff', ha='center', va='center', zorder=6)

    # =========================================================================
    # 4. PROJECTOR SCREEN (Top Wall)
    # =========================================================================
    screen_w = 680
    screen_h = 24
    screen_x = 640
    screen_y = ry1 - screen_h / 2
    
    scr_bar = FancyBboxPatch((screen_x, screen_y), screen_w, screen_h, boxstyle="round,pad=0,rounding_size=4",
                             facecolor='#090d16', edgecolor='#38bdf8', linewidth=1.8, zorder=6)
    ax.add_patch(scr_bar)
    ax.text(screen_x + screen_w / 2, screen_y + screen_h / 2, 'PROJECTOR SCREEN (16:9 WIDESCREEN)',
            fontsize=10.5, fontweight='bold', fontfamily=font_main, color='#ffffff',
            ha='center', va='center', zorder=7)
    
    cone_poly = patches.Polygon([
        (screen_x + 60, screen_y + screen_h),
        (screen_x + screen_w - 60, screen_y + screen_h),
        (screen_x + screen_w + 30, screen_y + screen_h + 170),
        (screen_x - 30, screen_y + screen_h + 170)
    ], facecolor='#38bdf8', alpha=0.07, edgecolor='none', zorder=2)
    ax.add_patch(cone_poly)

    # =========================================================================
    # 5. MAIN STAGE & ROSTRUM
    # =========================================================================
    stg_x = 520
    stg_y = 195
    stg_w = 900
    stg_h = 175
    
    stg_shadow = FancyBboxPatch((stg_x + 3, stg_y + 3), stg_w, stg_h, boxstyle="round,pad=0,rounding_size=10",
                                facecolor='#cbd5e1', edgecolor='none', zorder=2)
    ax.add_patch(stg_shadow)
    stg_box = FancyBboxPatch((stg_x, stg_y), stg_w, stg_h, boxstyle="round,pad=0,rounding_size=10",
                            facecolor=c_stage, edgecolor=c_stage_stroke, linewidth=2.2, zorder=3)
    ax.add_patch(stg_box)
    
    step_bar = FancyBboxPatch((stg_x + 80, stg_y + stg_h - 10), stg_w - 160, 8, boxstyle="round,pad=0,rounding_size=3",
                              facecolor='#bae6fd', edgecolor='#0284c7', linewidth=1, zorder=4)
    ax.add_patch(step_bar)
    ax.text(stg_x + stg_w / 2, stg_y + stg_h - 6, '▲ STAGE ACCESS STEPS ▲',
            fontsize=7.5, fontfamily=font_main, color='#0369a1', fontweight='bold', ha='center', va='center', zorder=5)

    ax.text(stg_x + stg_w * 0.62, stg_y + stg_h / 2 - 8, 'STAGE',
            fontsize=23, fontweight='bold', fontfamily=font_main, color='#0369a1', ha='center', va='center', zorder=4)
    ax.text(stg_x + stg_w * 0.62, stg_y + stg_h / 2 + 16, '[ Elevation: +0.45m • Main Presentation Area ]',
            fontsize=9.5, fontfamily=font_main, color='#0284c7', ha='center', va='center', zorder=4)

    # Rostrum on Left of Stage
    ros_x = stg_x + 45
    ros_y = stg_y + 30
    ros_w = 140
    ros_h = 115
    
    ros_box = FancyBboxPatch((ros_x, ros_y), ros_w, ros_h, boxstyle="round,pad=0,rounding_size=8",
                             facecolor='#ffffff', edgecolor='#0f172a', linewidth=1.8, zorder=5)
    ax.add_patch(ros_box)
    
    lec_desk = patches.Polygon([
        (ros_x + 25, ros_y + 30),
        (ros_x + ros_w - 25, ros_y + 30),
        (ros_x + ros_w - 35, ros_y + 75),
        (ros_x + 35, ros_y + 75)
    ], facecolor='#f1f5f9', edgecolor='#475569', linewidth=1.2, zorder=6)
    ax.add_patch(lec_desk)
    
    ax.plot([ros_x + ros_w/2], [ros_y + 45], marker='o', markersize=5, color='#ef4444', zorder=7)
    
    ax.text(ros_x + ros_w / 2, ros_y + 92, 'Rostrum',
            fontsize=13, fontweight='bold', fontfamily=font_main, color='#0f172a', ha='center', va='center', zorder=6)
    ax.text(ros_x + ros_w / 2, ros_y + 105, '(Lectern & Mic)',
            fontsize=8, fontfamily=font_main, color='#64748b', ha='center', va='center', zorder=6)

    # =========================================================================
    # 6. TECHNICAL BOOTH (AV, Sound, Lighting)
    # =========================================================================
    tech_x = 195
    tech_y = 195
    tech_w = 265
    tech_h = 175
    
    tech_box = FancyBboxPatch((tech_x, tech_y), tech_w, tech_h, boxstyle="round,pad=0,rounding_size=10",
                              facecolor='#f8fafc', edgecolor='#64748b', linewidth=2, zorder=3)
    ax.add_patch(tech_box)
    
    eq_desk1 = patches.Rectangle((tech_x + 25, tech_y + 25), tech_w - 50, 45,
                                 facecolor='#ffffff', edgecolor='#94a3b8', linewidth=1.2, zorder=4)
    ax.add_patch(eq_desk1)
    
    m1 = patches.Rectangle((tech_x + 55, tech_y + 32), 40, 22, facecolor='#334155', edgecolor='none', zorder=5)
    m2 = patches.Rectangle((tech_x + 105, tech_y + 32), 40, 22, facecolor='#334155', edgecolor='none', zorder=5)
    soundboard = patches.Rectangle((tech_x + 160, tech_y + 34), 60, 26, facecolor='#e2e8f0', edgecolor='#64748b', linewidth=1, zorder=5)
    ax.add_patch(m1)
    ax.add_patch(m2)
    ax.add_patch(soundboard)
    
    c1 = Circle((tech_x + 85, tech_y + 92), 12, facecolor='#cbd5e1', edgecolor='#475569', linewidth=1.2, zorder=5)
    c2 = Circle((tech_x + 185, tech_y + 92), 12, facecolor='#cbd5e1', edgecolor='#475569', linewidth=1.2, zorder=5)
    ax.add_patch(c1)
    ax.add_patch(c2)
    
    ax.text(tech_x + tech_w / 2, tech_y + 128, 'Technical',
            fontsize=15, fontweight='bold', fontfamily=font_main, color='#0f172a', ha='center', va='center', zorder=5)
    ax.text(tech_x + tech_w / 2, tech_y + 148, '[ AV • Soundboard • Recording ]',
            fontsize=8.5, fontfamily=font_main, color='#475569', ha='center', va='center', zorder=5)

    # =========================================================================
    # 7. REGISTRATION & CHECK-IN TABLE
    # =========================================================================
    reg_x = 195
    reg_y = 540
    reg_w = 140
    reg_h = 280
    
    reg_box = FancyBboxPatch((reg_x, reg_y), reg_w, reg_h, boxstyle="round,pad=0,rounding_size=10",
                             facecolor='#f0fdf4', edgecolor='#22c55e', linewidth=2, zorder=3)
    ax.add_patch(reg_box)
    
    tbl_inner = FancyBboxPatch((reg_x + 15, reg_y + 25), reg_w - 30, reg_h - 50, boxstyle="round,pad=0,rounding_size=6",
                               facecolor='#ffffff', edgecolor='#16a34a', linewidth=1.5, zorder=4)
    ax.add_patch(tbl_inner)
    
    ch_reg1 = Circle((reg_x + 35, reg_y + 75), 11, facecolor='#bbf7d0', edgecolor='#16a34a', linewidth=1.2, zorder=5)
    ch_reg2 = Circle((reg_x + 35, reg_y + 140), 11, facecolor='#bbf7d0', edgecolor='#16a34a', linewidth=1.2, zorder=5)
    ch_reg3 = Circle((reg_x + 35, reg_y + 205), 11, facecolor='#bbf7d0', edgecolor='#16a34a', linewidth=1.2, zorder=5)
    ax.add_patch(ch_reg1)
    ax.add_patch(ch_reg2)
    ax.add_patch(ch_reg3)
    
    ax.text(reg_x + reg_w * 0.65, reg_y + reg_h / 2, 'Registration Table',
            fontsize=14, fontweight='bold', fontfamily=font_main, color='#15803d',
            ha='center', va='center', rotation=90, zorder=5)
    ax.text(reg_x + reg_w * 0.82, reg_y + reg_h / 2, '[ Check-in • Badges • Kits ]',
            fontsize=7.5, fontfamily=font_main, color='#16a34a',
            ha='center', va='center', rotation=90, zorder=5)

    # Ingress Traffic Flow Arrow from Front Entrance past Registration to Audience
    flow_pts = [
        (rx1 + 35, 455),
        (355, 455),
        (375, 490),
        (425, 530)
    ]
    ax.plot([p[0] for p in flow_pts], [p[1] for p in flow_pts],
            color='#10b981', linestyle='--', linewidth=2.2, zorder=3)
    ax.annotate('', xy=(445, 555), xytext=(405, 510),
                arrowprops=dict(arrowstyle="->", color='#10b981', lw=2.5, mutation_scale=16), zorder=4)
    ax.text(375, 475, 'Attendee Ingress Path', fontsize=9, fontweight='bold', fontfamily=font_main,
            color='#047857', rotation=45, zorder=4)

    # =========================================================================
    # 8. AUDIENCE SEATING AREA
    # =========================================================================
    aud_x = 420
    aud_y = 420
    aud_w = 1000
    aud_h = 510
    
    aud_box = FancyBboxPatch((aud_x, aud_y), aud_w, aud_h, boxstyle="round,pad=0,rounding_size=12",
                            facecolor='#f8fafc', edgecolor='#cbd5e1', linewidth=1.8, linestyle='-', zorder=2)
    ax.add_patch(aud_box)
    
    aisle_w = 80
    aisle_x = aud_x + aud_w / 2 - aisle_w / 2
    aisle_rect = patches.Rectangle((aisle_x, aud_y + 10), aisle_w, aud_h - 20,
                                   facecolor='#ffffff', edgecolor='#e2e8f0', linestyle='--', linewidth=1, zorder=3)
    ax.add_patch(aisle_rect)
    ax.text(aisle_x + aisle_w / 2, aud_y + aud_h / 2, 'C E N T R A L   A I S L E   ( 1 . 8 m )',
            fontsize=8.5, fontweight='bold', fontfamily=font_main, color='#94a3b8',
            rotation=90, ha='center', va='center', zorder=4)

    ax.text(aud_x + aud_w / 2, aud_y + 45, 'AUDIENCE',
            fontsize=26, fontweight='bold', fontfamily=font_main, color='#0f172a', alpha=0.88,
            ha='center', va='center', zorder=4)
    ax.text(aud_x + aud_w / 2, aud_y + 72, 'Main Participant Seating • 6 Columns × 8 Rows • Capacity: ~60 Pax',
            fontsize=10, fontfamily=font_main, color='#64748b', ha='center', va='center', zorder=4)

    def draw_seminar_unit(tx, ty, tw=32, th=16, chair_r=7, has_power=False):
        pts = [
            (tx, ty + th),              # bottom-left (facing audience)
            (tx + 4, ty),               # top-left (facing stage)
            (tx + tw - 4, ty),          # top-right (facing stage)
            (tx + tw, ty + th)          # bottom-right (facing audience)
        ]
        tbl = patches.Polygon(pts, closed=True, facecolor='#ffffff', edgecolor='#334155', linewidth=1.2, zorder=5)
        ax.add_patch(tbl)
        
        ch_cy = ty + th + 11
        ch_cx = tx + tw / 2
        chair = Circle((ch_cx, ch_cy), chair_r, facecolor='#ffffff', edgecolor='#2563eb', linewidth=1.2, zorder=5)
        ax.add_patch(chair)
        
        lp = patches.Rectangle((tx + tw/2 - 6, ty + 3), 12, 8, facecolor='#f1f5f9', edgecolor='#94a3b8', linewidth=0.8, zorder=6)
        ax.add_patch(lp)
        
        if has_power:
            pwr = FancyBboxPatch((tx + tw - 3, ty + 2), 7, th - 4, boxstyle="round,pad=0,rounding_size=2",
                                facecolor='#fef3c7', edgecolor='#d97706', linewidth=1, zorder=7)
            ax.add_patch(pwr)

    cols_left = [aud_x + 55, aud_x + 185, aud_x + 315]
    cols_right = [aud_x + 560, aud_x + 690, aud_x + 820]
    rows_y = [aud_y + 105, aud_y + 155, aud_y + 205, aud_y + 255, aud_y + 315, aud_y + 365, aud_y + 415, aud_y + 465]
    
    for c_idx, cx in enumerate(cols_left + cols_right):
        for r_idx, ry in enumerate(rows_y):
            draw_seminar_unit(cx, ry, tw=48, th=16, chair_r=6.5, has_power=(r_idx in [0, 4]))
            draw_seminar_unit(cx + 52, ry, tw=48, th=16, chair_r=6.5, has_power=(r_idx in [3, 7]))

    # Front Walkway Aisle indicator
    ax.annotate('', xy=(aud_x + 50, 395), xytext=(aud_x + aud_w - 50, 395),
                arrowprops=dict(arrowstyle="<->", color='#94a3b8', lw=1.2), zorder=3)
    ax.text(aud_x + aud_w / 2, 387, 'Front Clearance Walkway (2.0m)',
            fontsize=8.5, fontfamily=font_main, color='#64748b', ha='center', va='center', zorder=4)

    # =========================================================================
    # 9. BOTTOM LEGEND & ACCREDITATION BAR
    # =========================================================================
    leg_y = 1010
    leg_box = FancyBboxPatch((rx1, leg_y), rx2 - rx1, 65, boxstyle="round,pad=0,rounding_size=8",
                             facecolor='#f8fafc', edgecolor='#e2e8f0', linewidth=1.2, zorder=3)
    ax.add_patch(leg_box)
    
    def draw_legend_item(lx, ly, symbol_type, text):
        if symbol_type == 'screen':
            b = FancyBboxPatch((lx, ly-6), 26, 12, boxstyle="round,pad=0,rounding_size=2",
                               facecolor='#090d16', edgecolor='#38bdf8', linewidth=1, zorder=5)
            ax.add_patch(b)
        elif symbol_type == 'stage':
            b = FancyBboxPatch((lx, ly-8), 24, 16, boxstyle="round,pad=0,rounding_size=3",
                               facecolor='#e0f2fe', edgecolor='#0284c7', linewidth=1.2, zorder=5)
            ax.add_patch(b)
        elif symbol_type == 'desk':
            b = patches.Rectangle((lx, ly-7), 16, 10, facecolor='#ffffff', edgecolor='#334155', linewidth=1, zorder=5)
            ax.add_patch(b)
            c = Circle((lx + 23, ly - 2), 5, facecolor='#ffffff', edgecolor='#2563eb', linewidth=1, zorder=5)
            ax.add_patch(c)
        elif symbol_type == 'power':
            b = FancyBboxPatch((lx, ly-6), 18, 12, boxstyle="round,pad=0,rounding_size=2",
                               facecolor='#fef3c7', edgecolor='#d97706', linewidth=1, zorder=5)
            ax.add_patch(b)
            ax.plot([lx + 9], [ly], marker='*', markersize=6, color='#d97706', zorder=6)
        elif symbol_type == 'door':
            ax.annotate('', xy=(lx + 20, ly), xytext=(lx, ly),
                        arrowprops=dict(arrowstyle="->", color=c_arrow, lw=2), zorder=5)
            
        ax.text(lx + 32, ly, text, fontsize=9.5, fontfamily=font_main, color='#334155', va='center', zorder=5)
        return lx + 36 + len(text) * 7.5

    leg_x = rx1 + 35
    leg_x = draw_legend_item(leg_x, leg_y + 32, 'screen', 'Projector Screen')
    leg_x = draw_legend_item(leg_x, leg_y + 32, 'stage', 'Stage & Rostrum')
    leg_x = draw_legend_item(leg_x, leg_y + 32, 'desk', 'Participant Table & Chair')
    leg_x = draw_legend_item(leg_x, leg_y + 32, 'power', 'Power Hub / Extension')
    leg_x = draw_legend_item(leg_x, leg_y + 32, 'door', 'Entry / Egress Flow')
    
    # North Arrow
    na_x = rx2 - 50
    na_y = leg_y + 32
    ax.annotate('N', xy=(na_x, na_y - 16), xytext=(na_x, na_y + 14),
                arrowprops=dict(facecolor='#0f172a', edgecolor='none', width=2, headwidth=8),
                ha='center', va='center', fontsize=9, fontweight='bold', fontfamily=font_main, color='#0f172a', zorder=5)

    plt.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    
    import os
    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(script_dir, 'bk1_floor_plan_enhanced.png')
    plt.savefig(out_path, dpi=dpi, facecolor='#ffffff', bbox_inches='tight')
    plt.close()
    print(f'Successfully generated {out_path}')

if __name__ == '__main__':
    create_enhanced_floor_plan()
