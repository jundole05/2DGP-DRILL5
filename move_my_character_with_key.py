from pico2d import *



TUK_WIDTH, TUK_HEIGHT = 1280, 1024
open_canvas(TUK_WIDTH, TUK_HEIGHT)
tuk_ground = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')


def handle_events():
    global running, dir, state, dir_y
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT:
                state = 2
                dir += 1
            elif event.key == SDLK_LEFT:
                state = 3
                dir-= 1
            elif event.key == SDLK_UP:
                state = 2
                dir_y += 1
            elif event.key == SDLK_DOWN:
                state = 3
                dir_y -= 1
            elif event.key == SDLK_ESCAPE:
                running = False
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                state = 0
                dir-= 1
            elif event.key == SDLK_LEFT:
                state = 1
                dir += 1
            elif event.key == SDLK_UP:
                state = 0
                dir_y -= 1
            elif event.key == SDLK_DOWN:
                state = 1
                dir_y += 1


running = True
state = 0;
x = 1280 // 2
y = 1024 // 2
frame = 0
dir = 0
dir_y = 0

# fill here
while running:
    if x < 50:
        x = 50
    elif x > TUK_WIDTH - 50:
        x = TUK_WIDTH - 50
    if y < 50:
        y = 50
    elif y > TUK_HEIGHT - 50:
        y = TUK_HEIGHT - 50
    if state == 0: # 오른쪽 보고 가만히 있을때
        clear_canvas()
        tuk_ground.draw(TUK_WIDTH // 2, TUK_HEIGHT // 2)
        character.clip_draw(frame*100, 300, 100, 100, x, y)
        update_canvas()
        handle_events()
        frame = (frame + 1) % 8
        x += dir * 5
        y += dir_y * 5
        delay(0.05)
    elif state == 1: # 왼쪽 보고 가만히 있을때
        clear_canvas()
        tuk_ground.draw(TUK_WIDTH // 2, TUK_HEIGHT // 2)
        character.clip_draw(frame*100, 200, 100, 100, x, y)
        update_canvas()
        handle_events()
        frame = (frame + 1) % 8
        x += dir * 5
        y += dir_y * 5
        delay(0.05)
    elif state == 2: # 오른쪽으로 이동
        clear_canvas()
        tuk_ground.draw(TUK_WIDTH // 2, TUK_HEIGHT // 2)
        character.clip_draw(frame*100, 100, 100, 100, x, y)
        update_canvas()
        handle_events()
        frame = (frame + 1) % 8
        x += dir * 5
        y += dir_y * 5
        delay(0.05)
    elif state == 3: # 왼쪽으로 이동
        clear_canvas()
        tuk_ground.draw(TUK_WIDTH // 2, TUK_HEIGHT // 2)
        character.clip_draw(frame*100, 0, 100, 100, x, y)
        update_canvas()
        handle_events()
        frame = (frame + 1) % 8
        x += dir * 5
        y += dir_y * 5
        delay(0.05)

close_canvas()

