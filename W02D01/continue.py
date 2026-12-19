# continue is like skip

ADVERTISEMENT = 'advertisement'

youtube_video_sequence = [ADVERTISEMENT, ADVERTISEMENT, 'part1', 'part2',
                          ADVERTISEMENT, 'part3', 'part4',
                          'part5', ADVERTISEMENT]

for video_part in youtube_video_sequence:
    if video_part == ADVERTISEMENT:
        continue  # you are skipping rest of the code in this code block
    print('Watching', video_part)

count = 11

while count > 0:
    count = count - 1
    if count in [2, 4, 6, 10]:
        continue
    print(100 + count)
