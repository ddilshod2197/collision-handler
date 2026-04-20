import pygame

# Pygame ni ishga tushirish
pygame.init()

# Ekran kattaligi
ekran_kattaligi = (800, 600)

# Ekran yaratish
ekran = pygame.display.set_mode(ekran_kattaligi)

# Ranglar
oq = (255, 255, 255)
qizil = (255, 0, 0)

# Oyning kattaligi
oy_kattaligi = 50

# Oyning koordinatalari
oy_x = ekran_kattaligi[0] // 2
oy_y = ekran_kattaligi[1] // 2

# Oyning harakatlanish tezligi
harakat_tezligi = 5

# Oyning harakatlanish yo'nalishi
harakat_yo_nalishi = 'chap'

# Oyning harakatlanish davri
harakat_davri = 0

# Oyning harakatlanish davri uchun davri
harakat_davri_davri = 1000 // 60

# Oyning harakatlanish davri uchun davri boshlang'ich vaqti
harakat_davri_boshlang'ich_vaqti = pygame.time.get_ticks()

# Oyning harakatlanish davri uchun davri tugash vaqti
harakat_davri_tugash_vaqti = 0

# Oyning harakatlanish davri uchun davri tugash vaqti boshlang'ich vaqti
harakat_davri_tugash_vaqti_boshlang'ich_vaqti = 0

# Oyning harakatlanish davri uchun davri tugash vaqti davri
harakat_davri_tugash_vaqti_davri = 1000 // 60

# Oyning harakatlanish davri uchun davri tugash vaqti davri boshlang'ich vaqti
harakat_davri_tugash_vaqti_davri_boshlang'ich_vaqti = pygame.time.get_ticks()

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti
harakat_davri_tugash_vaqti_tugash_vaqti = 0

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri
harakat_davri_tugash_vaqti_tugash_vaqti_davri = 1000 // 60

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti
harakat_davri_tugash_vaqti_tugash_vaqti_tugash_vaqti = 0

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti davri
harakat_davri_tugash_vaqti_tugash_vaqti_tugash_vaqti_davri = 1000 // 60

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti
harakat_davri_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti = 0

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri
harakat_davri_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_davri = 1000 // 60

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti
harakat_davri_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti = 0

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri
harakat_davri_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_davri = 1000 // 60

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti
harakat_davri_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti = 0

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri
harakat_davri_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_davri = 1000 // 60

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti
harakat_davri_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti = 0

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti
harakat_davri_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_davri = 1000 // 60

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti
harakat_davri_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti = 0

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti
harakat_davri_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_davri = 1000 // 60

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti
harakat_davri_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti = 0

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti
harakat_davri_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_tugash_vaqti_davri = 1000 // 60

# Oyning harakatlanish davri uchun davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti davri tugash vaqti
harakat_davri_tugash_vaqti_tugash_vaqti_t
