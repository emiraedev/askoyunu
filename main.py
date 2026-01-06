import pygame
import random
import math
import json
import os

# --- 1. SES GECIKMESINI ONLEMEK ICIN AYAR ---
try:
    pygame.mixer.pre_init(44100, -16, 1, 512)
except:
    pass

pygame.init()

# Android uyumluluk için ekran boyutlandırma
try:
    info = pygame.display.Info()
    WIDTH, HEIGHT = info.current_w, info.current_h
except:
    # Android'de sorun olursa varsayılan değerler
    WIDTH, HEIGHT = 1080, 1920

FPS = 60
BALLOON_RADIUS = 50
BALLOON_DIAMETER = 100

# --- 2. DUZELTME: TURKCE KARAKTERLER INGILIZCEYE CEVRILDI ---
ASK_NOTLARI = [
    "Seni Seviyorum!",
    "Gulusun Dunyaya Bedel",
    "Iyi ki Varsin Prenses",
    "Sen Benim Her Seyimsin",
    "Gozlerin Cok Guzel",
    "Kalbimin Tek Sahibisin",
    "Ozledim",
]

COLORS = {
    'bg_top': (40, 20, 60),
    'bg_bot': (255, 100, 150),
    'white': (255, 255, 255),
    'heart': (255, 50, 80),
    'gold': (255, 215, 0),
    'text': (255, 240, 245),
    'accent': (255, 105, 180)
}

BALLOON_COLORS = [
    (255, 105, 180), (186, 85, 211), (100, 149, 237),
    (255, 160, 122), (60, 179, 113)
]

ASSETS_DIR = "karakterler"
SOUND_DIR = "sesler"

try:
    pygame.mixer.init()
except:
    pass

# --- 3. DUZELTME: TAM EKRAN MODU (Android uyumlu) ---
try:
    # Android'de FULLSCREEN sorun çıkarabilir, önce deneyelim
    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
except:
    # Başarısız olursa pencere modu kullan
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ask Oyunu")
clock = pygame.time.Clock()

# --- 4. DUZELTME: TELEFONDA OLMAYAN FONTLAR YERINE 'NONE' KULLANILDI ---
# SysFont("Segoe UI") Android'de calismaz ve oyunu cokertir.
font_xl = pygame.font.Font(None, 80)
font_lg = pygame.font.Font(None, 50)
font_md = pygame.font.Font(None, 28)
font_sm = pygame.font.Font(None, 20)

class SoundManager:
    def __init__(self):
        self.sounds = {}
        # Klasor yoksa hata verme, gec
        if not os.path.exists(SOUND_DIR):
            try: os.makedirs(SOUND_DIR)
            except: pass
        
        try:
            music_path = os.path.join(SOUND_DIR, "music.mp3")
            if os.path.exists(music_path):
                pygame.mixer.music.load(music_path)
                pygame.mixer.music.set_volume(0.3)
                pygame.mixer.music.play(-1)
            
            self.load_sound('pop', "pop.wav", 0.4)
            self.load_sound('error', "error.wav", 0.6)
            self.load_sound('win', "win.wav", 0.5)
            self.load_sound('glass', "glass.wav", 0.7)
                
        except Exception as e:
            print("Ses sistemi hatasi (onemsiz):", e)

    def load_sound(self, name, filename, vol):
        path = os.path.join(SOUND_DIR, filename)
        if os.path.exists(path):
            self.sounds[name] = pygame.mixer.Sound(path)
            self.sounds[name].set_volume(vol)

    def play(self, name):
        if name in self.sounds:
            self.sounds[name].play()

sound_manager = SoundManager()

def make_circle_image(image):
    w, h = image.get_size()
    min_side = min(w, h)
    tx, ty = (w - min_side) // 2, (h - min_side) // 2
    image = image.subsurface((tx, ty, min_side, min_side)).copy()
    image = pygame.transform.smoothscale(image, (BALLOON_DIAMETER, BALLOON_DIAMETER))
    mask = pygame.Surface((BALLOON_DIAMETER, BALLOON_DIAMETER), pygame.SRCALPHA)
    pygame.draw.circle(mask, (255, 255, 255), (BALLOON_RADIUS, BALLOON_RADIUS), BALLOON_RADIUS)
    final_img = pygame.Surface((BALLOON_DIAMETER, BALLOON_DIAMETER), pygame.SRCALPHA)
    final_img.blit(image, (0, 0))
    final_img.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
    return final_img

def draw_heart_shape(surface, color, x, y, size):
    r = size // 2
    pygame.draw.circle(surface, color, (int(x - r/2), int(y - r/2)), int(r/1.5))
    pygame.draw.circle(surface, color, (int(x + r/2), int(y - r/2)), int(r/1.5))
    points = [(x - r * 1.3, y - r/4), (x + r * 1.3, y - r/4), (x, y + r * 1.2)]
    pygame.draw.polygon(surface, color, points)

class AssetManager:
    def __init__(self):
        self.skins = []
        self.load_skins()

    def load_skins(self):
        self.skins = [{'name': 'Balon', 'score_req': 0, 'image': None}]
        if not os.path.exists(ASSETS_DIR): 
            try: os.makedirs(ASSETS_DIR)
            except: pass
            
        for file in os.listdir(ASSETS_DIR):
            if file.endswith((".png", ".jpg", ".jpeg")):
                try:
                    parts = file.split('_')
                    score = int(parts[0]) if parts[0].isdigit() else 0
                    name = parts[1].split('.')[0].capitalize()
                    img = make_circle_image(pygame.image.load(os.path.join(ASSETS_DIR, file)).convert_alpha())
                    self.skins.append({'name': name, 'score_req': score, 'image': img})
                except: pass
        self.skins.sort(key=lambda x: x['score_req'])

asset_manager = AssetManager()

class FloatingText:
    def __init__(self, x, y, text):
        self.x, self.y, self.text = x, y, text
        self.life, self.color, self.alpha = 200, (255, 255, 255), 255
    def update(self):
        self.y -= 1.0
        self.life -= 2
        if self.life < 50: self.alpha -= 5
    def draw(self, surface):
        if self.life > 0:
            txt = font_md.render(self.text, True, self.color); txt.set_alpha(max(0, self.alpha))
            shd = font_md.render(self.text, True, (50,0,50)); shd.set_alpha(max(0, self.alpha))
            surface.blit(shd, (self.x-txt.get_width()//2+2, self.y+2))
            surface.blit(txt, (self.x-txt.get_width()//2, self.y))

class HeartParticle:
    def __init__(self, x, y, color):
        self.x, self.y, self.color = x, y, color
        self.size = random.randint(6, 12)
        self.vx, self.vy = random.uniform(-5, 5), random.uniform(-5, 5)
        self.life = 255
    def update(self):
        self.x += self.vx; self.y += self.vy; self.vy += 0.1; self.life -= 6; self.size = max(0, self.size-0.1)
    def draw(self, surface):
        if self.life > 0 and self.size > 2:
            s = pygame.Surface((int(self.size*3), int(self.size*3)), pygame.SRCALPHA)
            draw_heart_shape(s, (*self.color, self.life), self.size*1.5, self.size*1.5, self.size)
            surface.blit(s, (self.x-self.size, self.y-self.size))

class Balloon:
    def __init__(self, speed_mult, skin_image):
        self.r = BALLOON_RADIUS
        self.x = random.randint(self.r + 20, WIDTH - self.r - 20)
        self.y = HEIGHT + self.r
        self.skin = skin_image
        chance = random.random()
        if chance < 0.12: 
            self.type = "bomb"; self.color = (50, 50, 50); self.points = 0; self.speed = random.uniform(3, 5)*speed_mult
        elif chance < 0.25: 
            self.type = "love"; self.color = COLORS['heart']; self.points = 20; self.speed = random.uniform(2, 4)*speed_mult
        elif chance < 0.35: 
            self.type = "gold"; self.color = COLORS['gold']; self.points = 50; self.speed = random.uniform(5, 8)*speed_mult
        else: 
            self.type = "normal"; self.color = random.choice(BALLOON_COLORS); self.points = 10; self.speed = random.uniform(3, 6)*speed_mult
        self.offset = random.random()*100; self.wobble_freq = random.uniform(0.05, 0.1)

    def move(self):
        self.y -= self.speed
        self.x += math.sin(self.y * self.wobble_freq + self.offset) * 2

    def draw(self, surface):
        pygame.draw.line(surface, (220, 220, 220), (self.x, self.y+self.r), (self.x, self.y+self.r+40), 2)
        if self.type == "love":
            draw_heart_shape(surface, self.color, self.x, self.y, self.r*1.2)
            pygame.draw.circle(surface, (255,255,255), (int(self.x+15), int(self.y-15)), 5)
        elif self.type != "bomb" and self.skin:
            surface.blit(self.skin, self.skin.get_rect(center=(int(self.x), int(self.y))))
            if self.type == "gold": pygame.draw.circle(surface, (255,215,0), (int(self.x), int(self.y)), self.r, 3)
        else:
            pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.r)
            pygame.draw.ellipse(surface, (255,255,255,100), (self.x-20, self.y-30, 25, 15))
        
        if self.type == "bomb":
            for i in range(8):
                ang = (i/8)*6.28 + pygame.time.get_ticks()/500
                pygame.draw.line(surface, (40,40,40), (self.x+math.cos(ang)*(self.r-5), self.y+math.sin(ang)*(self.r-5)), (self.x+math.cos(ang)*(self.r+15), self.y+math.sin(ang)*(self.r+15)), 6)
            pygame.draw.line(surface, COLORS['heart'], (self.x-10, self.y-10), (self.x+10, self.y+10), 4)
            pygame.draw.line(surface, COLORS['heart'], (self.x+10, self.y-10), (self.x-10, self.y+10), 4)

    def is_hit(self, pos):
        return math.hypot(pos[0]-self.x, pos[1]-self.y) < (self.r + (10 if self.type=="bomb" else 0))

def main():
    state = "MENU"
    score = 0
    lives = 3
    high_score = 0
    selected_skin = 0
    
    balloons = []
    particles = []
    texts = []

    if os.path.exists("save.json"):
        try:
            with open("save.json", "r") as f:
                d = json.load(f)
                high_score = d.get("high_score", 0)
                selected_skin = d.get("selected_skin_index", 0)
        except: pass

    running = True
    while running:
        for y in range(0, HEIGHT, 4):
            c = [COLORS['bg_top'][i] + (COLORS['bg_bot'][i]-COLORS['bg_top'][i])*y/HEIGHT for i in range(3)]
            pygame.draw.line(screen, c, (0,y), (WIDTH,y), 4)

        mx, my = pygame.mouse.get_pos()
        click = False
        for e in pygame.event.get():
            if e.type == pygame.QUIT: running = False
            if e.type == pygame.MOUSEBUTTONDOWN: click = True

        if state == "MENU":
            draw_heart_shape(screen, COLORS['heart'], WIDTH//2, 80, 40)
            title = font_xl.render("Ezgi & Emir", True, COLORS['white'])
            screen.blit(title, (WIDTH//2 - title.get_width()//2, 130))

            hs_txt = font_md.render(f"En Yuksek Skor: {high_score}", True, (200, 200, 250))
            screen.blit(hs_txt, (WIDTH//2 - hs_txt.get_width()//2, 230))
            
            btn_play = pygame.Rect(WIDTH//2-120, 300, 240, 70)
            pygame.draw.rect(screen, COLORS['accent'], btn_play, border_radius=25)
            pygame.draw.rect(screen, COLORS['white'], btn_play, width=3, border_radius=25)
            txt_play = font_lg.render("OYNA", True, COLORS['white'])
            screen.blit(txt_play, (btn_play.centerx-txt_play.get_width()//2, btn_play.centery-txt_play.get_height()//2))

            btn_shop = pygame.Rect(WIDTH//2-120, 390, 240, 70)
            pygame.draw.rect(screen, COLORS['gold'], btn_shop, border_radius=25)
            txt_shop = font_md.render("KARAKTERLER", True, COLORS['white'])
            screen.blit(txt_shop, (btn_shop.centerx-txt_shop.get_width()//2, btn_shop.centery-txt_shop.get_height()//2))

            if click:
                if btn_play.collidepoint((mx,my)): 
                    state = "GAME"; score=0; lives=3
                    balloons=[]; particles=[]; texts=[]
                    sound_manager.play('pop')
                if btn_shop.collidepoint((mx,my)): state = "SHOP"

        elif state == "SHOP":
            overlay = pygame.Surface((WIDTH,HEIGHT), pygame.SRCALPHA); overlay.fill((0,0,0,200)); screen.blit(overlay, (0,0))
            back_btn = pygame.Rect(WIDTH//2-80, HEIGHT-80, 160, 50)
            pygame.draw.rect(screen, COLORS['white'], back_btn, border_radius=10)
            b_txt = font_md.render("MENU", True, (0,0,0)); screen.blit(b_txt, (back_btn.centerx-b_txt.get_width()//2, back_btn.centery-b_txt.get_height()//2))
            if click and back_btn.collidepoint((mx,my)): state = "MENU"

            start_x, start_y = 100, 100
            for i, skin in enumerate(asset_manager.skins):
                col, row = i % 4, i // 4
                rect = pygame.Rect(start_x + col*160, start_y + row*160, 140, 140)
                locked = high_score < skin['score_req']
                selected = (i == selected_skin)
                color = COLORS['accent'] if selected else ((50,50,50) if locked else (100,100,100))
                pygame.draw.rect(screen, color, rect, border_radius=15)
                if selected: pygame.draw.rect(screen, COLORS['white'], rect, 4, border_radius=15)
                
                if skin['image']: screen.blit(pygame.transform.smoothscale(skin['image'], (80, 80)), (rect.centerx-40, rect.centery-50))
                else: screen.blit(font_xl.render("?", True, (200,200,200)), (rect.centerx-20, rect.centery-60))
                
                name_t = font_sm.render(skin['name'], True, COLORS['white'])
                screen.blit(name_t, (rect.centerx - name_t.get_width()//2, rect.bottom - 30))
                if locked: screen.blit(font_sm.render(f"Kilit: {skin['score_req']}", True, (255,100,100)), (rect.centerx-30, rect.centery))
                
                if click and rect.collidepoint((mx,my)) and not locked:
                    selected_skin = i
                    with open("save.json", "w") as f: json.dump({"high_score": high_score, "selected_skin_index": selected_skin}, f)

        elif state == "GAME":
            if random.randint(0, 50) == 0:
                current_img = asset_manager.skins[selected_skin]['image'] if selected_skin < len(asset_manager.skins) else None
                balloons.append(Balloon(1.0 + score/1000, current_img))

            for b in reversed(balloons):
                b.move(); b.draw(screen)
                if b.is_hit((mx,my)) and click:
                    if b.type == "bomb":
                        lives -= 1
                        sound_manager.play('error')
                        for _ in range(20): particles.append(HeartParticle(b.x, b.y, (50, 50, 50)))
                    elif b.type == "love":
                        texts.append(FloatingText(b.x, b.y, random.choice(ASK_NOTLARI)))
                        score += b.points
                        sound_manager.play('win')
                        for _ in range(20): particles.append(HeartParticle(b.x, b.y, (255, 0, 100)))
                    else:
                        score += b.points
                        sound_manager.play('pop')
                        for _ in range(10): particles.append(HeartParticle(b.x, b.y, b.color))
                    balloons.remove(b); click = False
                elif b.y < -100: balloons.remove(b)

            for t in reversed(texts): 
                t.update(); t.draw(screen)
                if t.life <= 0: texts.remove(t)
            
            for p in reversed(particles): 
                p.update(); p.draw(screen)
                if p.life <= 0: particles.remove(p)

            if lives <= 0:
                state = "GAMEOVER"
                if score > high_score:
                    high_score = score
                    with open("save.json", "w") as f: json.dump({"high_score": high_score, "selected_skin_index": selected_skin}, f)
            
            screen.blit(font_md.render(f"Skor: {score}", True, COLORS['white']), (20,20))
            screen.blit(font_md.render(f"Can: {lives}", True, COLORS['heart']), (WIDTH-200, 20))

        elif state == "GAMEOVER":
            overlay = pygame.Surface((WIDTH, HEIGHT)); overlay.set_alpha(150); overlay.fill((0,0,0)); screen.blit(overlay, (0,0))
            screen.blit(font_xl.render("   Oyun Bitti", True, COLORS['white']), (WIDTH//2-250, HEIGHT//2-60))
            screen.blit(font_lg.render(f"Skorun: {score}", True, COLORS['accent']), (WIDTH//2-100, HEIGHT//2+20))
            screen.blit(font_sm.render("Tekrar denemek icin tikla", True, (200,200,200)), (WIDTH//2-100, HEIGHT//2+90))
            if click: state = "MENU"

        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()

if __name__ == "__main__":
    main()