import os
import random
import sys
import pygame as pg
import time


WIDTH, HEIGHT = 1100, 650
DELTA = {
    pg.K_UP: (0, -5),
    pg.K_DOWN: (0, +5),
    pg.K_LEFT: (-5, 0),
    pg.K_RIGHT: (+5, 0),
}
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def check_bound(rct: pg.Rect) -> tuple[bool, bool]:
    """
    引数：こうかとんRect or 爆弾Rect（Surfaceじゃないよ）
    戻り値：タプル（横方向判定結果，縦方向判定結果）
    画面内ならTrue，画面外ならFalse
    """
    yoko, tate = True, True
    if rct.left < 0 or WIDTH < rct.right:  # 横方向のはみ出し判定
        yoko = False
    if rct.top < 0 or HEIGHT < rct.bottom:  # 縦方向のはみ出し判定
        tate = False
    return yoko, tate


def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
    bb_img = pg.Surface((20, 20))  # 空のSurfaceの作成
    pg.draw.circle(bb_img, (255, 0, 0), (10, 10), 10)  # 赤い円の描画
    bb_img.set_colorkey((0, 0, 0))  # 黒部分の透過
    bb_rct = bb_img.get_rect()  # 爆弾Rectの取得
    bb_rct.centerx = random.randint(0, WIDTH)  # 爆弾の初期横座標
    bb_rct.centery = random.randint(0, HEIGHT)  # 爆弾の初期縦座標
    vx, vy = +5, +5  # 爆弾の速度
    clock = pg.time.Clock()
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
        
        if kk_rct.colliderect(bb_rct):
            gameover(screen)
            return #ゲームオーバー
        screen.blit(bg_img, [0, 0])

        

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]
        # if key_lst[pg.K_UP]:
        #     sum_mv[1] -= 5
        # if key_lst[pg.K_DOWN]:
        #     sum_mv[1] += 5
        # if key_lst[pg.K_LEFT]:
        #     sum_mv[0] -= 5
        # if key_lst[pg.K_RIGHT]:
        #     sum_mv[0] += 5
        for key, mv in DELTA.items():
            if key_lst[key]:
                sum_mv[0] += mv[0]  # 横移動量
                sum_mv[1] += mv[1]  # 縦移動量
        kk_rct.move_ip(sum_mv)
        if check_bound(kk_rct) != (True, True):
            # 横か縦のどちらかがはみ出ていたら
            kk_rct.move_ip(-sum_mv[0], -sum_mv[1])  # 更新前の位置に戻す
        screen.blit(kk_img, kk_rct)

        bb_rct.move_ip(vx, vy)  # 爆弾の移動
        yoko, tate = check_bound(bb_rct)
        if not yoko:  # 横方向にはみ出ていたら
            vx *= -1  # vxの符号を反転させる
        if not tate:  # 縦方向にはみ出ていたら
            vy *= -1  # vyの符号を反転させる


        screen.blit(bb_img, bb_rct)  # 爆弾の描画
        pg.display.update()
        tmr += 1
        clock.tick(50)
def init_bb_imgs() -> tuple[list[pg.Surface], list[int]]:
    bb_imgs = []
    for r in range(1, 11):
        bb_img = pg.Surface((20 * r, 20 * r))
        pg.draw.circle(bb_img, (255, 0, 0), (10 * r, 10 * r), 10 * r)
        bb_img.set_colorkey((0, 0, 0))
        bb_imgs.append(bb_img)
    bb_accs = [a for a in range(1, 11)]
    return bb_imgs, bb_accs
    bb_imgs, bb_accs = init_bb_imgs()  
    bb_rct = bb_imgs[0].get_rect()  
    bb_rct.centerx = random.randint(0, WIDTH)  
    bb_rct.centery = random.randint(0, HEIGHT) 
    vx, vy = +5, +5  
    
    avx = vx * bb_accs[min(tmr // 500, 9)]
    avy = vy * bb_accs[min(tmr // 500, 9)]
    bb_img = bb_imgs[min(tmr // 500, 9)]
    bb_rct.width = bb_img.get_rect().width
    bb_rct.height = bb_img.get_rect().height

    bb_rct.move_ip(avx, avy)  
    yoko, tate = check_bound(bb_rct)
    if not yoko:  
        vx *= -1  
    if not tate:  
        vy *= -1  

    screen.blit(bb_img, bb_rct)  


def gameover(screen: pg.Surface) -> None:
    bo_img = pg.Surface((WIDTH, HEIGHT))
    pg.draw.rect(bo_img, (0, 0, 0), pg.Rect(0, 0, WIDTH, HEIGHT))
    bo_img.set_alpha(200)

    fonto = pg.font.Font(None, 80)
    txt = fonto.render("Game Over", True, (255, 255, 255))
    txt_rct = txt.get_rect(center=(WIDTH // 2, HEIGHT // 2))

    kk_cry_img = pg.image.load("fig/8.png")
    kk_cry_rct_left = kk_cry_img.get_rect(center=(WIDTH // 2 - 200, HEIGHT // 2))
    kk_cry_rct_right = kk_cry_img.get_rect(center=(WIDTH // 2 + 200, HEIGHT // 2))

    screen.blit(bo_img, [0, 0])
    screen.blit(txt, txt_rct)
    screen.blit(kk_cry_img, kk_cry_rct_left)
    screen.blit(kk_cry_img, kk_cry_rct_right)
    

    pg.display.update()
    time.sleep(5)

     
if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()